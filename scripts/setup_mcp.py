"""Create .venv, install MCP dependencies, and merge research-tools into Antigravity's mcp_config.json."""

from __future__ import annotations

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
        subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)], check=True)
    else:
        print(f"Using existing virtual environment at {VENV_DIR}.")
    return venv_python


def install_requirements(venv_python: Path) -> None:
    print(f"Installing dependencies from {REQUIREMENTS}...")
    subprocess.run(
        [str(venv_python), "-m", "pip", "install", "-r", str(REQUIREMENTS)],
        check=True,
    )


def merge_mcp_config(config_path: Path, server_entry: dict) -> bool:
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
        print(f"Updated Antigravity MCP config: {config_path}")
        return True
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not auto-update {config_path}: {exc}")
        return False


def main() -> int:
    venv_python = ensure_venv()
    install_requirements(venv_python)

    server_entry = {
        "command": str(venv_python),
        "args": [str(SERVER_SCRIPT)],
    }
    snippet = {"mcpServers": {"research-tools": server_entry}}

    primary_config = Path.home() / ".gemini" / "config" / "mcp_config.json"
    legacy_config = Path.home() / ".gemini" / "antigravity" / "mcp_config.json"

    updated = merge_mcp_config(primary_config, server_entry)
    if legacy_config.exists():
        merge_mcp_config(legacy_config, server_entry)

    print("\nMCP server configuration (`research-tools`):")
    print(json.dumps(snippet, indent=2))

    if not updated:
        print(f"\nAdd the block above manually to: {primary_config}")

    print("\nNext step: Open Antigravity -> Additional Options (...) -> MCP Servers -> Refresh.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
