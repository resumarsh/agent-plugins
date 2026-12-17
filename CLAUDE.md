# CLAUDE.md

Agent plugins and client configs for resumarsh. The server lives in the private
`resumarsh/resumarsh` repository; this public repository holds only what an agent
loads: plugin manifests, skills (Markdown instructions) and MCP client configs.

## Layout

- `.claude-plugin/marketplace.json` — the Claude Code marketplace (`resumarsh`).
- `plugins/resumarsh/` — the one plugin: `.claude-plugin/plugin.json`, `.mcp.json`
  (the remote MCP server, OAuth, no headers) and `skills/<name>/SKILL.md`.
- `plugins/resumarsh/.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json` —
  the same plugin for Codex (shared skills and `.mcp.json`).
- `plugins/resumarsh/.claude-plugin/icon.png` — the square app icon from
  `frontend/public/brand/icon-512.png` in the server repository; replace it from there.
- `clients/` — the same MCP endpoint for Cursor, VS Code, Codex and ChatGPT.
- `AGENTS.md` — the entry point for agents that do not load Claude Code plugins.
- `scripts/validate.py` — structural checks CI runs; `claude plugin validate .` too.

## Rules

- **⛔ No secrets, ever.** This repository is public. No tokens, no
  `Authorization` headers in configs (a header also stops OAuth from starting), no
  private URLs, no customer or employer data in examples.
- **⛔ Skills must only name tools that exist.** The MCP tools are listed in
  `skills/edit-resume/SKILL.md` and match `frontend/lib/mcp/tools.ts` in the server
  repository. When the server adds a tool, update the skills in the same change that
  documents it; never describe a planned tool as available.
- **Skills never seal, attest, publish or delete on their own.** They draft, ask,
  and write approved drafts. Keep that line in every skill that writes.
- **The plugin `name` in `marketplace.json` must equal the one in `plugin.json`**,
  or install by name fails. The Codex manifest uses the same name and version.
- Bump `version` in both manifests together for any change users should pick up.
- Comments and skill text carry the *why*: `⛔` marks a rule that must not be
  reversed, `⚠` a trap someone already fell into.
- Run `python3 scripts/validate.py` and `claude plugin validate .` before pushing.
