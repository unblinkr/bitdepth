"""The MCP server, its card and its registry file say the same thing."""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MCP_JS = (ROOT / "site" / "api" / "mcp.js").read_text()
CARD = json.loads((ROOT / "site" / ".well-known" / "mcp.json").read_text())
SERVER = json.loads((ROOT / "server.json").read_text())


def test_card_lists_every_tool():
    assert CARD["tools"] == re.findall(r'^    name: "(\w+)"', MCP_JS, re.M)


def test_versions_and_urls_agree():
    code = re.search(r'const SERVER = .*version: "([^"]+)"', MCP_JS).group(1)
    assert code == CARD["version"] == SERVER["version"]
    assert SERVER["remotes"][0]["url"] == CARD["servers"][0]["url"]
    assert len(SERVER["description"]) <= 100


@pytest.mark.skipif(shutil.which("node") is None, reason="needs node")
def test_usage_line_holds_no_arguments_or_free_text():
    js = """
import { usageLine } from "./site/api/mcp.js";
console.log(usageLine("get_scorecard", "Claude-User (claude.ai; me@example.com)", true));
console.log(usageLine("made up tool", "", false));
"""
    out = subprocess.run(["node", "--input-type=module", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    a, b = (json.loads(x) for x in out.splitlines())
    assert a == {"evt": "mcp_tool_call", "tool": "get_scorecard", "client": "Claude-User", "ok": True}
    assert b == {"evt": "mcp_tool_call", "tool": "unknown", "client": "unknown", "ok": False}
