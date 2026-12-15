#!/usr/bin/env python3
"""Exercise real official SDK handshakes over stdio or loopback HTTP; no build."""
from __future__ import annotations

import argparse
import asyncio
from contextlib import asynccontextmanager
import json
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
from typing import Any, AsyncIterator

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client


HERE = Path(__file__).resolve().parent
EXPECTED_TOOLS = {"android_status", "android_doctor", "android_build_plan",
                  "android_run_gradle", "android_devices", "android_logcat"}


def result_json(result: Any) -> dict[str, Any]:
    if result.isError:
        raise AssertionError(f"MCP tool failed: {result.content}")
    if isinstance(result.structuredContent, dict):
        data = result.structuredContent
    else:
        data = json.loads(next(block.text for block in result.content if block.type == "text"))
    assert isinstance(data, dict), "Tool result is not a JSON object"
    assert "status" in data, "Tool result lacks explicit status"
    return data


@asynccontextmanager
async def connection(transport: str, root: Path) -> AsyncIterator[ClientSession]:
    args = [str(HERE / "server.py"), "--repo-root", str(root)]
    if transport == "stdio":
        parameters = StdioServerParameters(command=sys.executable, args=args, cwd=str(HERE))
        async with stdio_client(parameters) as (read, write):
            async with ClientSession(read, write) as session:
                yield session
        return
    with socket.socket() as allocator:
        allocator.bind(("127.0.0.1", 0))
        port = allocator.getsockname()[1]
    args.extend(["--transport", "streamable-http", "--port", str(port)])
    with tempfile.TemporaryFile() as logs:
        process = subprocess.Popen([sys.executable, *args], stdin=subprocess.DEVNULL,
                                   stdout=logs, stderr=logs, cwd=HERE)
        try:
            deadline = time.monotonic() + 15
            while True:
                if process.poll() is not None:
                    logs.seek(0)
                    raise AssertionError("HTTP server exited: " + logs.read()[-8192:].decode("utf-8", "replace"))
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                        break
                except OSError:
                    if time.monotonic() >= deadline:
                        raise AssertionError("Loopback HTTP server did not become ready")
                    await asyncio.sleep(0.1)
            # A loopback connection must not inherit an external HTTP/SOCKS proxy.
            async with httpx.AsyncClient(trust_env=False) as http_client:
                async with streamable_http_client(f"http://127.0.0.1:{port}/mcp", http_client=http_client) as (read, write, _):
                    async with ClientSession(read, write) as session:
                        yield session
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


async def smoke(transport: str, root: Path) -> dict[str, Any]:
    async with connection(transport, root) as session:
        initialized = await session.initialize()
        listed = await session.list_tools()
        actual_names = {tool.name for tool in listed.tools}
        assert EXPECTED_TOOLS <= actual_names, actual_names
        status = result_json(await session.call_tool("android_status", {}))
        doctor = result_json(await session.call_tool("android_doctor", {}))
        plan = result_json(await session.call_tool("android_build_plan", {"task": ":app:assembleDebug"}))
        assert status["repo_root"] == str(root)
        assert doctor["expected"]["sdl"] == "3.4.22"
        assert doctor["status"] in {"ready", "blocked"}
        assert plan["executed"] is False
        assert plan["status"] == doctor["status"]
        assert plan["command"][-1] == ":app:assembleDebug"
        blocked_execution_checked = False
        if doctor["status"] == "blocked":
            assert doctor["blockers"] and plan["blockers"]
            assert doctor["ready_to_run_task"] is False
            # Exercise the refusal path; this cannot invoke Gradle while blocked.
            denied = result_json(await session.call_tool("android_run_gradle", {"task": ":app:assembleDebug"}))
            assert denied["status"] == "blocked" and denied["executed"] is False
            blocked_execution_checked = True
        return {"status": "passed", "transport": transport,
                "server": initialized.serverInfo.name, "tools": sorted(actual_names),
                "doctor_status": doctor["status"], "plan_executed": False,
                "blocked_execution_checked": blocked_execution_checked,
                "apk_built": False, "device_tested": False}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transport", choices=("stdio", "streamable-http"), default="stdio")
    parser.add_argument("--repo-root", type=Path, default=HERE.parents[1])
    args = parser.parse_args()
    result = asyncio.run(asyncio.wait_for(smoke(args.transport, args.repo_root.resolve()), timeout=90))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
