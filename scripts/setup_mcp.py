"""Create .venv, install MCP dependencies, and merge research-tools into Antigravity, Claude, or Cursor MCP config."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = ROOT / ".venv"
REQUIREMENTS = ROOT / "mcp-server" / "requirements.txt"
SERVER_SCRIPT = ROOT / "mcp-server" / "research_mcp.py"


def get_venv_python() -> Path:
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def ensure_venv() -> Path:
    venv_python = get_venv_python()
    if not venv_python.exists():
        print(f"Creating virtual environment at {VENV_DIR}...")
        subprocess.run([sys.executable, "-m", "venv", str(venv_DIR)], check=True)
    else:
        print(f"Using existing virtual environment at {VENV_DIR}.")
    return venv_python


def install_requirements(venv_python: Path) -> None:
    print(f"Installing dependencies from {REQUIREMENTS}...")
    subprocess.run(
        [str(venv_python), "-m", "pip", "install", "-r", str(REQUIREMENTS)],
        check=True,
    )


def get_client_configs(client: str) -> list[tuple[str, Path]]:
    home = Path.home()
    targets: list[tuple[str, Path]] = []

    if client in {"antigravity", "all"}:
        targets.append(("Antigravity", home / ".gemini" / "config" / "mcp_config.json"))
        legacy = home / ".gemini" / "antigravity" / "mcp_config.json"
        if legacy.exists():
            targets.append(("Antigravity (legacy)", legacy))

    if client in {"claude", "all"}:
        if os.name == "nt":
            appdata = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
            claude_path = appdata / "Claude" / "claude_desktop_config.json"
        elif sys.platform == "darwin":
            claude_path = home / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
        else:
            claude_path = home / ".config" / "Claude" / "claude_desktop_config.json"
        targets.append(("Claude Desktop", claude_path))

    if client in {"cursor", "all"}:
        targets.append(("Cursor", home / ".cursor" / "mcp.json"))

    return targets


def merge_mcp_config(label: str, config_path: Path, server_entry: dict) -> bool:
    try:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        if config_path.exists():
            raw = config_path.read_text(encoding="utf-8").strip()
            data = json.loads(raw) if raw else {}
        else:
            data = {}
        if not isinstance(data, dict):
            data = {}
        servers = data.setdefault("mcpServers", {})
        if not isinstance(servers, dict):
            servers = {}
            data["mcpServers"] = servers
        servers["research-tools"] = server_entry
        config_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {label} MCP config: {config_path}")
        return True
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not auto-update {label} config ({config_path}): {exc}")
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Set up the research-tools MCP server.")
    parser.add_argument(
        "--client",
        choices=["antigravity", "claude", "cursor", "all"],
        default="antigravity",
        help="Target MCP client config to update (default: antigravity).",
    )
    parser.add_argument(
        "--skip-install",
        action="store_true",
        help="Skip pip install if .venv is already prepared.",
    )
    args = parser.parse_args()

    venv_python = ensure_venv()
    if not args.skip_install:
        install_requirements(venv_python)

    server_entry = {
        "command": str(venv_python),
        "args": [str(SERVER_SCRIPT)],
    }
    snippet = {"mcpServers": {"research-tools": server_entry}}

    any_failed = False
    for label, path in get_client_configs(args.client):
        if not merge_mcp_config(label, path, server_entry):
            any_failed = True

    print("\nMCP server configuration (`research-tools`):")
    print(json.dumps(snippet, indent=2))

    if any_failed:
        print("\nAdd the block above manually to any client config that could not be updated automatically.")

    if args.client in {"antigravity", "all"}:
        print("\nAntigravity: Open Additional Options (...) -> MCP Servers -> Refresh.")
    if args.client in {"claude", "all"}:
        print("Claude Desktop: Restart Claude Desktop to load `research-tools`.")
    if args.client in {"cursor", "all"}:
        print("Cursor: Open Settings -> MCP -> Refresh `research-tools`.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
