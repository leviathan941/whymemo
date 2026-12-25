"""Opt-in MCP round trip for a local Engram 3.9.0 binary."""

import asyncio
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PROJECT = "demo1"
TIMEOUT_SECONDS = 10
CONTENT = """Status: provisional
Scope: release
Symbol: Queue::onComplete
Because: Вызов синхронный.
DependsOn: demo1/facts/inline
Source: fixture/review/98137"""


@unittest.skipUnless(sys.platform == "linux", "The provider baseline targets Linux")
class EngramSmokeTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.binary = Path(os.environ["WHYMEMO_ENGRAM"]).resolve(strict=True)
        local = ROOT / ".local"
        local.mkdir(exist_ok=True)
        temp = TemporaryDirectory(dir=local)
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        data = self.home / "data"
        self.env = {
            "HOME": str(self.home),
            "TMPDIR": str(self.home),
            "GIT_CEILING_DIRECTORIES": str(local),
            "PATH": "/usr/bin:/bin",
            "ENGRAM_DATA_DIR": str(data),
            "ENGRAM_SOCKET": str(self.home / "socket"),
            "ENGRAM_NO_UPDATE_CHECK": "1",
        }
        self.assertEqual(self.cli("version").strip(), "engram 3.9.0")
        self.assertIn(str(data / "engram.db"), self.cli("stats"))

    def cli(self, *args: str) -> str:
        return subprocess.check_output(
            [self.binary, *args], cwd=self.home, env=self.env,
            timeout=TIMEOUT_SECONDS, encoding="utf-8",
        )

    async def asyncSetUp(self) -> None:
        self.server = await asyncio.create_subprocess_exec(
            self.binary, "mcp", "--tools=core", "--project", PROJECT,
            cwd=self.home, env=self.env, stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
        )
        self.addAsyncCleanup(self.stop)
        self.request_id = 0
        await self.request(
            method="initialize",
            params={
                "protocolVersion": "2025-03-26",
                "clientInfo": {"name": "whymemo-smoke", "version": "1"},
                "capabilities": {},
            },
        )
        self.server.stdin.write(b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n')

    async def stop(self) -> None:
        self.server.stdin.close()
        try:
            await asyncio.wait_for(self.server.wait(), timeout=TIMEOUT_SECONDS)
        except TimeoutError:
            if self.server.returncode is None:
                self.server.kill()
                await self.server.wait()
                raise
        self.assertEqual(self.server.returncode, 0)

    async def request(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        self.request_id += 1
        message = {"jsonrpc": "2.0", "id": self.request_id, "method": method, "params": params}
        self.server.stdin.write(json.dumps(message).encode() + b"\n")
        async with asyncio.timeout(TIMEOUT_SECONDS):
            while line := await self.server.stdout.readline():
                reply = json.loads(line)
                if "id" in reply:
                    self.assertEqual(reply["id"], self.request_id)
                    self.assertNotIn("error", reply)
                    return reply["result"]
        self.fail("Engram closed stdout before responding")

    async def call(self, name: str, **arguments: object) -> dict[str, Any]:
        result = await self.request(
            method="tools/call", params={"name": name, "arguments": arguments},
        )
        self.assertFalse(result.get("isError"), result)
        return json.loads(result["content"][0]["text"])

    async def test_round_trip(self) -> None:
        saved = await self.call(
            name="mem_save", title="Omit callback guard", type="decision",
            topic_key="demo1/queue/release", content=CONTENT, capture_prompt=False,
        )
        self.assertFalse(saved["truncation"]["truncated"])
        hits = await self.call(name="mem_search", query="98137", response_format="compact")
        (hit,) = hits["results"]
        self.assertEqual(hit["project"], PROJECT)
        self.assertEqual(hit["sync_id"], saved["sync_id"])
        record = await self.call(name="mem_get_observation", id=hit["id"])
        self.assertIn(CONTENT, record["result"])
        self.assertIn(f"Project: {PROJECT}", record["result"])
        revised = CONTENT.replace("provisional", "accepted")
        await self.call(
            name="mem_update", id=hit["id"], expected_project=PROJECT, content=revised,
        )
        record = await self.call(name="mem_get_observation", id=hit["id"], include_history=True)
        self.assertIn(revised, record["result"])
        self.assertEqual(record["history"][0]["content"], CONTENT)

    async def test_provider_normalizes_topic_but_preserves_body_case(self) -> None:
        key = "demo1/AT-13/beta-timeout"
        body = f"Key: {key}\nSources: AT-13"
        await self.call(
            name="mem_save", title="Timeout", content=body,
            topic_key=key, capture_prompt=False,
        )
        hits = await self.call(name="mem_search", query="timeout", response_format="compact")
        (hit,) = hits["results"]
        self.assertEqual(hit["topic_key"], key.lower())
        record = await self.call(name="mem_get_observation", id=hit["id"])
        self.assertIn(body, record["result"])

    async def ledger(self, **request: object) -> list[dict[str, Any]] | str:
        script = ROOT / "skills" / "whymemo-import" / "scripts" / "ledger.py"
        child = await asyncio.create_subprocess_exec(
            sys.executable, "-B", script, cwd=self.home, env=self.env,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        )
        try:
            async with asyncio.timeout(TIMEOUT_SECONDS):
                result, _ = await child.communicate(json.dumps(request).encode())
        finally:
            if child.returncode is None:
                child.kill()
                await child.wait()
        self.assertEqual(child.returncode, 0)
        return json.loads(result)

    async def test_interrupted_import(self) -> None:
        unit = {"id": "turn-9", "revision": "r3"}
        check = dict(op="check", store="fixture", project=PROJECT, source="chat", units=[unit])
        (pending,) = await self.ledger(**check)
        key = "demo1/queue/release"
        await self.ledger(op="stage", ticket=pending["ticket"], keys=[key])
        body = f"Key: {key}\n{CONTENT}"
        saved = await self.call(
            name="mem_save", title="Delivery decision", type="decision",
            content=body, topic_key=key, capture_prompt=False,
        )
        # A new process sees the unfinished unit after the provider has committed.
        (retry,) = await self.ledger(**check)
        self.assertEqual(retry["state"], "resume")
        (planned,) = retry["planned"]
        hits = await self.call(
            name="mem_search", project=PROJECT, query=planned, response_format="compact",
        )
        (hit,) = hits["results"]
        self.assertEqual(hit["sync_id"], saved["sync_id"])
        self.assertEqual(hit["project"], PROJECT)
        self.assertEqual(hit["topic_key"], key)
        record = await self.call(name="mem_get_observation", id=hit["id"], include_history=True)
        self.assertIn(body, record["result"])
        self.assertIn(f"Project: {PROJECT}", record["result"])
        self.assertEqual(record["history"], [])
        await self.ledger(op="finish", ticket=retry["ticket"], keys=[planned])
        self.assertEqual(
            await self.ledger(**check),
            [{"id": unit["id"], "state": "skip", "keys": [key]}],
        )

    async def test_import_write_boundaries(self) -> None:
        saved = await self.call(
            name="mem_save", title="Boundary", content=CONTENT,
            topic_key="demo1/queue/boundary", capture_prompt=False,
        )
        args = {"id": saved["id"], "expected_project": "unrelated", "content": "other"}
        refusal = await self.request(
            method="tools/call", params={"name": "mem_update", "arguments": args},
        )
        self.assertTrue(refusal["isError"])
        current = await self.call(name="mem_get_observation", id=saved["id"])
        self.assertIn(CONTENT, current["result"])
        await self.call(
            name="mem_update", id=saved["id"], expected_project=PROJECT, content="new evidence",
        )
        fresh = await self.call(name="mem_get_observation", id=saved["id"])
        self.assertNotEqual(current["result"], fresh["result"])
        large = await self.call(
            name="mem_save", title="Oversized fixture", content="x" * 50_001,
            topic_key="demo1/queue/oversize", capture_prompt=False,
        )
        self.assertTrue(large["truncation"]["truncated"])

    async def test_audit_search_is_bounded_and_preserves_knowledge(self) -> None:
        # The core profile limits each search to 20 results without a cursor.
        limit = 20
        for index in range(limit + 1):
            key = f"demo1/fixture/{index}"
            await self.call(
                name="mem_save", title=f"Case {index}", type="decision",
                topic_key=key, content=f"Key: {key}\n{CONTENT}", capture_prompt=False,
            )
        snapshot = self.home / "observations.json"
        self.cli("export", str(snapshot), "--project", PROJECT)
        before = json.loads(snapshot.read_bytes())
        self.assertEqual(len(before["observations"]), limit + 1)

        hits = await self.call(
            name="mem_search", project=PROJECT, query="98137",
            response_format="compact", limit=limit + 1,
        )
        self.assertEqual(len({hit["sync_id"] for hit in hits["results"]}), limit)
        for hit in hits["results"]:
            self.assertEqual(hit["project"], PROJECT)
            record = await self.call(name="mem_get_observation", id=hit["id"])
            self.assertIn(f"Key: {hit['topic_key']}\n", record["result"])
            self.assertIn(f"Project: {PROJECT}", record["result"])

        self.cli("export", str(snapshot), "--project", PROJECT)
        after = json.loads(snapshot.read_bytes())
        for field in ("observations", "relations", "prompts", "sessions"):
            self.assertEqual(before.get(field), after.get(field), field)
