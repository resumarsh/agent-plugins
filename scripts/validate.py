#!/usr/bin/env python3
"""Structural checks for the marketplace, the plugins and the client configs.

`claude plugin validate .` is the authoritative check; this script adds the rules
that tool does not know about (see CLAUDE.md) and runs without the Claude CLI.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors: list[str] = []


def load(path: pathlib.Path):
    try:
        return json.loads(path.read_text())
    except Exception as exc:  # noqa: BLE001 - report every parse failure
        errors.append(f"{path.relative_to(ROOT)}: {exc}")
        return None


def frontmatter(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


market = load(ROOT / ".claude-plugin/marketplace.json") or {}
load(ROOT / ".agents/plugins/marketplace.json")
for key in ("name", "owner", "plugins"):
    if key not in market:
        errors.append(f"marketplace.json: missing {key}")

for entry in market.get("plugins", []):
    src = entry.get("source", "")
    if not (isinstance(src, str) and src.startswith("./")) or ".." in src:
        errors.append(f"marketplace.json: plugin {entry.get('name')}: source must be a ./relative path")
        continue
    pdir = ROOT / src
    manifest = load(pdir / ".claude-plugin/plugin.json") or {}
    # ⛔ Install by name breaks when these differ.
    if manifest.get("name") != entry.get("name"):
        errors.append(f"{src}: plugin.json name {manifest.get('name')!r} != marketplace entry {entry.get('name')!r}")
    if entry.get("version") and manifest.get("version") != entry.get("version"):
        errors.append(f"{src}: version differs between marketplace.json and plugin.json")
    codex = pdir / ".codex-plugin/plugin.json"
    if codex.exists():
        cm = load(codex) or {}
        if cm.get("name") != manifest.get("name") or cm.get("version") != manifest.get("version"):
            errors.append(f"{src}: Codex and Claude manifests disagree on name or version")
    mcp = pdir / ".mcp.json"
    if mcp.exists():
        servers = (load(mcp) or {}).get("mcpServers", {})
        for name, cfg in servers.items():
            # ⚠ A url without type is read as stdio; a header stops OAuth from starting.
            if "url" in cfg and cfg.get("type") not in ("http", "streamable-http", "sse"):
                errors.append(f"{src}/.mcp.json: {name}: remote server needs type http")
            if "headers" in cfg:
                errors.append(f"{src}/.mcp.json: {name}: no headers in a public config (secrets; and it disables OAuth)")
    for skill in sorted((pdir / "skills").glob("*/SKILL.md")):
        fm = frontmatter(skill)
        if not fm.get("description"):
            errors.append(f"{skill.relative_to(ROOT)}: description is required")
        if fm.get("name") and fm["name"] != skill.parent.name:
            errors.append(f"{skill.relative_to(ROOT)}: name {fm['name']!r} != directory {skill.parent.name!r}")

for cfg in sorted((ROOT / "clients").rglob("*.json")):
    load(cfg)

# ⛔ Public repository: nothing that looks like a credential.
SECRET = re.compile(r"(rsm_[A-Za-z0-9]{8,}|Bearer\s+[A-Za-z0-9._-]{12,}|sk_(live|test)_[A-Za-z0-9]+)")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".json", ".toml", ".yml", ".yaml"}:
        if SECRET.search(f.read_text(errors="ignore")):
            errors.append(f"{f.relative_to(ROOT)}: looks like it contains a credential")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("ok: marketplace, plugins, skills and client configs")
