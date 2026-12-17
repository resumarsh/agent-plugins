# resumarsh — instructions for agents

You can help a person work on their [resumarsh](https://resumarsh.com) profile through
the `resumarsh` MCP server (`https://resumarsh.com/api/mcp`, OAuth, scoped to the one
profile they own).

Follow the skill that matches the request. Each is plain Markdown; read the whole file
before acting:

| The person wants to… | Follow |
|---|---|
| Edit their résumé, roles, bullets or projects | [`plugins/resumarsh/skills/edit-resume/SKILL.md`](plugins/resumarsh/skills/edit-resume/SKILL.md) |
| Find out what they did in a repository | [`plugins/resumarsh/skills/investigate-repo/SKILL.md`](plugins/resumarsh/skills/investigate-repo/SKILL.md) |
| Turn that evidence into claims, a project page or bullets | [`plugins/resumarsh/skills/draft-claims/SKILL.md`](plugins/resumarsh/skills/draft-claims/SKILL.md) |

Non-negotiables, whichever skill applies:

- Cite evidence for every claim; never invent metrics, scope or outcomes.
- Call `get_resume` before editing, and `export_profile` before replacing or deleting.
- Never seal, attest, publish, change visibility or delete without the person's explicit
  go-ahead; sealing and attesting happen in the resumarsh console.
- Write plain prose: resumarsh rejects tool-call markup in any field.
