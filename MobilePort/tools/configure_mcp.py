#!/usr/bin/env python3
"""Print host-specific MCP client configuration without changing client settings."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys


def make_config(client: str, repo_root: Path, python: Path, port: int = 8765) -> str:
    root = repo_root.expanduser().resolve()
    server = root / "MobilePort" / "mcp" / "server.py"
    if not server.is_file():
        raise ValueError(f"MCP server not found: {server}")
    if not 1024 <= port <= 65535:
        raise ValueError("port must be between 1024 and 65535")
    if client == "android-studio":
        return json.dumps({"mcpServers": {"ran-android-native": {
            "httpUrl": f"http://127.0.0.1:{port}/mcp"
        }}}, indent=2)
    # Preserve a venv's executable path: resolving its symlink would select the
    # base Python and lose the environment where the MCP SDK was installed.
    interpreter = Path(os.path.abspath(python.expanduser()))
    if not interpreter.is_file():
        raise ValueError(f"Python interpreter not found: {interpreter}")
    args = [str(server), "--repo-root", str(root)]
    if client == "codex":
        # JSON string/array escaping is compatible with these TOML basic values.
        return "\n".join([
            '[mcp_servers."ran-android-native"]',
            "command = " + json.dumps(str(interpreter), ensure_ascii=False),
            "args = " + json.dumps(args, ensure_ascii=False),
        ])
    if client in {"cursor", "claude"}:
        return json.dumps({"mcpServers": {"ran-android-native": {
            "command": str(interpreter), "args": args
        }}}, indent=2)
    raise ValueError(f"Unsupported client: {client}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", required=True,
                        choices=["android-studio", "codex", "cursor", "claude"])
    parser.add_argument("--repo-root", type=Path,
                        default=Path(__file__).resolve().parents[2])
    parser.add_argument("--python", type=Path, default=Path(sys.executable),
                        help="Interpreter with MobilePort/mcp/requirements.txt installed")
    parser.add_argument("--port", type=int, default=8765,
                        help="Loopback HTTP port for Android Studio (default: 8765)")
    args = parser.parse_args()
    try:
        print(make_config(args.client, args.repo_root, args.python, args.port))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
