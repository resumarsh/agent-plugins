# resumarsh agent plugins

Plugins, skills and client configs that let an AI agent work on your
[resumarsh](https://resumarsh.com) profile: edit your résumé and projects, investigate
your repositories into a cited evidence ledger, and draft evidence-backed claims.

Everything that touches your data goes through the resumarsh MCP server
(`https://resumarsh.com/api/mcp`), which signs you in with OAuth and is scoped to the
one profile you own. This repository holds no server code and no secrets — only the
instructions and configuration your agent loads. They are public on purpose: you can
read exactly what the agent is told to do with your work.

> **You need a profile first.** Claim a handle at
> [resumarsh.com/start](https://resumarsh.com/start); the MCP sign-in refuses an
> account that owns no profile.

## Claude Code

```bash
claude plugin marketplace add resumarsh/agent-plugins
```

```bash
claude plugin install resumarsh@resumarsh
```

Then, in a session, run `/mcp`, pick **resumarsh** and authenticate once in the
browser. The plugin adds three skills, used automatically when relevant or by name:

| Skill | What it does | Writes to resumarsh? |
|---|---|---|
| `/resumarsh:edit-resume` | Read and edit your résumé and projects safely: backup first, confirm before anything destructive | Yes, after you confirm |
| `/resumarsh:investigate-repo` | Build a cited evidence ledger of *your* work in a repository: commits, PRs, releases, docs, papers | No |
| `/resumarsh:draft-claims` | Turn the ledger into claims, a project write-up and résumé bullets you review item by item, then write what you approve | Résumé and projects, after approval; claims are sealed by you in the console |

A typical session: *"Investigate github.com/me/project, then draft claims and a
project page from it."* The agent uses whatever repository access your session has
(a local clone, the `gh` CLI, or a GitHub MCP server) to read the evidence.

## Other clients

The MCP server works with any client that supports remote MCP with OAuth. Configs are
in [`clients/`](clients/); the skill files under
[`plugins/resumarsh/skills/`](plugins/resumarsh/skills/) are plain Markdown and can be
given to any agent as instructions (see [`AGENTS.md`](AGENTS.md)).

| Client | Setup |
|---|---|
| Cursor | Copy [`clients/cursor/mcp.json`](clients/cursor/mcp.json) to `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global) |
| VS Code | Copy [`clients/vscode/mcp.json`](clients/vscode/mcp.json) to `.vscode/mcp.json` |
| Codex | Plugin (skills + MCP): clone this repository, `codex plugin marketplace add /path/to/agent-plugins`, then `codex plugin add resumarsh@resumarsh`. MCP only: append [`clients/codex/config.toml`](clients/codex/config.toml) to `~/.codex/config.toml`. |
| ChatGPT | See [`clients/chatgpt/README.md`](clients/chatgpt/README.md) |
| Claude web and desktop | Settings ▸ Connectors ▸ Add custom connector ▸ `https://resumarsh.com/api/mcp` |

Each client opens the resumarsh sign-in the first time it connects.

## Ground rules the skills enforce

- **Evidence, not narrative.** Every drafted claim cites something a stranger can
  open: a commit, a pull request, a release, a paper.
- **Never invented.** No metric, scope or outcome that is not in the evidence.
- **You decide.** Drafts are reviewed item by item. Sealing, attesting, sharing and
  publishing are yours, in the resumarsh console.
- **Backups first.** The agent exports your profile before replacing or deleting
  anything.

## Status

| Capability | Where it runs today |
|---|---|
| Résumé, sections, roles, bullets, projects | MCP tools (this plugin) |
| Investigating repositories | Your agent's own repository access |
| Claims: create, ground, seal | resumarsh.com/console/claims (MCP tools planned) |
| Prior-inventions schedules | resumarsh.com/console/inventions (when enabled for you) |

## Contributing

Validate before you push:

```bash
python3 scripts/validate.py
```

```bash
claude plugin validate .
```

See [`CLAUDE.md`](CLAUDE.md) for the conventions.
