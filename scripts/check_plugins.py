"""Check that the plugin packages in this repository stay valid and in step.

Standard library only. Run from the repository root: python scripts/check_plugins.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "plugins/issueflow"
EDITORS = ROOT / "plugins/issueflow-editors"
MCP_URL = "https://api.issueflow.cloud/mcp"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def skill_files(plugin):
    base = plugin / "skills"
    return {
        p.relative_to(base).as_posix(): p.read_text(encoding="utf-8")
        for p in base.rglob("*")
        if p.is_file()
    }


def main():
    problems = []

    if skill_files(CLAUDE) != skill_files(EDITORS):
        problems.append("skills differ between plugins/issueflow and plugins/issueflow-editors")

    for name, text in skill_files(EDITORS).items():
        found = re.search(r"^name: (.+)$", text, re.M)
        if name.endswith("SKILL.md") and (not found or found[1].strip() != name.split("/")[0]):
            problems.append(f"skill name does not match its folder: {name}")

    cursor = load(EDITORS / ".cursor-plugin/plugin.json")
    antigravity = load(EDITORS / ".antigravity-plugin/plugin.json")
    for field in ("name", "version", "description", "logo"):
        if cursor[field] != antigravity[field]:
            problems.append(f"{field} differs between the Cursor and Antigravity manifests")
    if not (EDITORS / cursor["logo"]).is_file():
        problems.append("the logo file is missing")

    for path in (CLAUDE / ".mcp.json", EDITORS / "mcp.json", EDITORS / "mcp_config.json"):
        if load(path)["mcpServers"]["issueflow"]["url"] != MCP_URL:
            problems.append(f"unexpected server address in {path.relative_to(ROOT).as_posix()}")

    for market in (".claude-plugin", ".cursor-plugin"):
        for entry in load(ROOT / market / "marketplace.json")["plugins"]:
            manifest = ROOT / entry["source"] / market / "plugin.json"
            if not manifest.is_file() or load(manifest)["name"] != entry["name"]:
                problems.append(f"{market}/marketplace.json points to a missing or different plugin")

    for problem in problems:
        print(f"ERROR: {problem}")
    if not problems:
        print("All plugin packages are valid and in step.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
