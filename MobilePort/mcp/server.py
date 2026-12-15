#!/usr/bin/env python3
"""Official MCP SDK adapter for the local native Android development CLI."""
from __future__ import annotations

import argparse
import asyncio
import importlib.util
from pathlib import Path
import sys
import threading
from typing import Any, Literal

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations


# Import our sibling tool, not a module supplied by the working directory or
# the optional project root. Importing this server never starts a transport.
_TOOL_PATH = Path(__file__).resolve().parents[1] / "tools/android_devtools.py"
_SPEC = importlib.util.spec_from_file_location("ran_native_android_devtools", _TOOL_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"Cannot load local Android tools from {_TOOL_PATH}")
devtools = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(devtools)

Task = Literal[":app:assembleDebug", ":app:externalNativeBuildDebug",
               ":app:lintDebug", ":app:testDebugUnitTest", "tasks"]
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
BUILD = ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True)


def create_server(root: str | Path | None = None, *, port: int = 8765) -> FastMCP:
    if isinstance(port, bool) or not 1 <= port <= 65535:
        raise ValueError("port must be between 1 and 65535")
    selected_root = devtools.repo_root(root)
    app = FastMCP(
        "ran-native-android",
        instructions="Local RAN SDL 3.4.22 Android diagnostics and fixed debug tasks. Read doctor/build_plan before a build. Missing prerequisites are reported, never silently installed. No game/device success is implied by a tool response.",
        host="127.0.0.1", port=port, streamable_http_path="/mcp",
        json_response=True, stateless_http=True,
        transport_security=TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=["127.0.0.1:*", "localhost:*"],
            allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
        ),
    )
    build_lock = threading.Lock()

    @app.tool(annotations=READ_ONLY)
    async def android_status() -> dict[str, Any]:
        """Inspect actual repository Gradle/CMake pins; never run a build."""
        return await asyncio.to_thread(devtools.inspect_project, selected_root)

    @app.tool(annotations=READ_ONLY)
    async def android_doctor() -> dict[str, Any]:
        """Check JDK, SDK/NDK/CMake, Gradle wrapper and SDL AAR; report blockers without installing anything."""
        return await asyncio.to_thread(devtools.doctor, selected_root)

    @app.tool(annotations=READ_ONLY)
    async def android_build_plan(task: Task = ":app:assembleDebug", offline: bool = False) -> dict[str, Any]:
        """Return fixed Gradle arguments and preflight; do not execute them."""
        return await asyncio.to_thread(devtools.build_plan, selected_root, task=task, offline=offline)

    @app.tool(annotations=BUILD)
    async def android_run_gradle(task: Task = ":app:assembleDebug", timeout: int = 600,
                                 offline: bool = False) -> dict[str, Any]:
        """Explicitly run an allowed debug task after preflight, with bounded logs and timeout (1–1800 seconds). May resolve pinned Gradle dependencies; never install SDK packages."""
        if not build_lock.acquire(blocking=False):
            return {"status": "blocked", "executed": False, "blockers": ["A Gradle invocation is already running in this MCP server."]}
        try:
            return await asyncio.to_thread(devtools.run_gradle, selected_root, task=task,
                                           timeout=timeout, offline=offline)
        finally:
            build_lock.release()

    @app.tool(annotations=READ_ONLY)
    async def android_devices() -> dict[str, Any]:
        """Read adb devices -l, including online/offline/unauthorized state. Never install an app."""
        return await asyncio.to_thread(devtools.devices, selected_root)

    @app.tool(annotations=READ_ONLY)
    async def android_logcat(serial: str, lines: int = 200) -> dict[str, Any]:
        """Read a bounded logcat snapshot (1–2000 lines) from one explicit online device serial; never clear logs."""
        return await asyncio.to_thread(devtools.logcat, selected_root, serial=serial, lines=lines)

    return app


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, help="Explicit project root; default is script-relative.")
    parser.add_argument("--transport", choices=("stdio", "streamable-http"), default="stdio")
    parser.add_argument("--port", type=int, default=8765, help="Loopback HTTP port; host is always 127.0.0.1.")
    args = parser.parse_args()
    try:
        app = create_server(args.repo_root, port=args.port)
    except ValueError as exc:
        parser.error(str(exc))
    # Protocol output belongs exclusively to the SDK; diagnostics go to stderr.
    app.run(transport=args.transport)


if __name__ == "__main__":
    main()
