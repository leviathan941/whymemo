"""Track explicitly selected import units. Accept one JSON request on stdin."""

import hashlib
import json
import os
import re
import secrets
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from typing import Any

KEY = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,255}")


def digest(*parts: str) -> str:
    payload = json.dumps(parts, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def required(value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected a nonempty string")
    return value


class ImportLedger:
    def __init__(self, db: sqlite3.Connection) -> None:
        self.db = db
        db.execute("""CREATE TABLE IF NOT EXISTS units (
            identity TEXT PRIMARY KEY,
            version TEXT NOT NULL,
            ticket TEXT UNIQUE NOT NULL,
            previous TEXT NOT NULL,
            planned TEXT,
            complete INTEGER NOT NULL DEFAULT 0,
            updated TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

    def check(self, request: dict[str, Any]) -> list[dict[str, Any]]:
        scope = [required(request.get(k)) for k in ("store", "project", "source")]
        units = request.get("units")
        if not isinstance(units, list):
            raise ValueError("expected an array of units")
        results = []
        seen = set()
        for unit in units:
            if not isinstance(unit, dict) or set(unit) not in (
                {"id", "revision"}, {"id", "text"}
            ):
                raise ValueError("each unit needs id and either revision or text")
            name = required(unit["id"])
            if name in seen:
                raise ValueError("duplicate unit ID in batch")
            seen.add(name)
            field = "revision" if "revision" in unit else "text"
            version = digest(field, required(unit[field]))
            state = self.lookup(identity=digest(*scope, name), version=version)
            results.append({"id": name, **state})
        return results

    def lookup(self, identity: str, version: str) -> dict[str, Any]:
        row = self.db.execute(
            "SELECT * FROM units WHERE identity = ?", (identity,)
        ).fetchone()
        if row and row["version"] == version:
            if row["complete"]:
                return {"state": "skip", "keys": json.loads(row["planned"])}
            return {
                "state": "resume" if row["planned"] is not None else "inspect",
                "ticket": row["ticket"],
                "previous": json.loads(row["previous"]),
                "planned": json.loads(row["planned"] or "null"),
            }

        # A correction can arrive while a prior save is still unconfirmed.
        previous = set()
        if row:
            previous.update(json.loads(row["previous"]))
            previous.update(json.loads(row["planned"] or "[]"))
        ticket = secrets.token_hex(16)
        self.db.execute(
            """INSERT OR REPLACE INTO units (identity, version, ticket, previous)
               VALUES (?, ?, ?, ?)""",
            (identity, version, ticket, json.dumps(sorted(previous))),
        )
        return {"state": "inspect", "ticket": ticket, "previous": sorted(previous)}

    def checkpoint(self, request: dict[str, Any]) -> str:
        ticket = required(request.get("ticket"))
        keys = request.get("keys")
        if not isinstance(keys, list) or not all(
            isinstance(k, str) and KEY.fullmatch(k) for k in keys
        ):
            raise ValueError("expected a list of technical record keys")
        planned = json.dumps(sorted(set(keys)))
        row = self.db.execute(
            "SELECT planned, complete FROM units WHERE ticket = ?", (ticket,)
        ).fetchone()
        if not row:
            raise ValueError("unknown or stale ticket, check the source again")
        if row["planned"] is not None and row["planned"] != planned:
            raise ValueError("keys differ from the staged records")
        if row["complete"]:
            return "complete"
        if request["op"] == "stage":
            self.db.execute(
                "UPDATE units SET planned = ?, updated = CURRENT_TIMESTAMP WHERE ticket = ?",
                (planned, ticket),
            )
            return "staged"
        if row["planned"] is None:
            raise ValueError("stage all keys before finishing")
        self.db.execute(
            "UPDATE units SET complete = 1, updated = CURRENT_TIMESTAMP WHERE ticket = ?",
            (ticket,),
        )
        return "complete"

    def run(self, request: dict[str, Any]) -> object:
        if not isinstance(request, dict) or request.get("op") not in ("check", "stage", "finish"):
            raise ValueError("expected check, stage or finish")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if request["op"] == "check":
                return self.check(request=request)
            return self.checkpoint(request=request)


def main() -> None:
    try:
        request = json.loads(sys.stdin.buffer.read())
        directory = Path.home() / ".whymemo"
        if os.name == "posix":
            os.umask(0o077)
        directory.mkdir(mode=0o700, exist_ok=True)
        path = directory / "imports.sqlite3"
        if directory.is_symlink() or path.is_symlink():
            raise ValueError("use a private directory and regular ledger file")
        if os.name == "posix":
            for entry in (directory, path):
                if entry.exists() and entry.stat().st_mode & 0o077:
                    raise ValueError("restrict ledger directory and file to the current user")
        with closing(sqlite3.connect(path)) as db:
            db.row_factory = sqlite3.Row
            print(json.dumps(ImportLedger(db=db).run(request=request)))
    except (ValueError, sqlite3.Error, OSError) as exc:
        sys.exit(f"Import progress unavailable: {exc}")


if __name__ == "__main__":
    main()
