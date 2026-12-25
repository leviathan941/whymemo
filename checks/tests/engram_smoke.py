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
