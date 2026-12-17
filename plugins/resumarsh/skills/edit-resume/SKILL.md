---
name: edit-resume
description: Safely read and edit a resumarsh résumé and projects through the resumarsh MCP server — profile header, sections, roles, bullets, ordering and showcase projects — with a backup first and the owner's confirmation before anything destructive. Use when the user asks to update, reword, reorder, add or remove anything on their resumarsh profile.
---

# Edit a resumarsh résumé

The résumé lives in resumarsh's database; the `resumarsh` MCP server is the editing
surface. A connection is scoped to the one profile the person owns.

## Tools

| Tool | Use | Watch out |
|---|---|---|
| `get_resume` | Read everything: header, skills, socials, sections, events, nested bullets | **Call first, every session.** Titles are match keys. |
| `export_profile` | Full JSON backup (résumé, projects, audiences) | Take one before any replacement or delete; give it to the person to keep. |
| `update_profile` | Header fields; only fields you pass change | `skills` and `socials` are **full replacements**. |
| `upsert_section` | Create or update a section by title | |
| `upsert_event` | Create or update one role by section + title | Does not touch bullets. |
| `set_event_items` | Replace **all** bullets of one role | Send the complete list, including bullets you are keeping. |
| `reorder_events` | Order roles most-recent-first | List every title in the section. |
| `delete_event` | Delete a role and everything under it | **Irreversible.** Only with explicit confirmation, after a backup. |
| `upsert_project` | Create or update a project by slug | `published: false` keeps it a draft. |

## Workflow

1. `get_resume`. Summarise what is there if the person has not seen it in a while.
2. Agree the change in plain language. For rewrites, show before → after.
3. Backup (`export_profile`) before `set_event_items`, `delete_event`, or replacing
   `skills`/`socials`.
4. Make the smallest call that does the job; re-read with `get_resume` to confirm.
5. Say what changed, in a sentence per call.

## Writing rules

- The person's voice, past tense for past roles, no claims the person has not made.
- Numbers only when the person gave them or a cited source has them.
- Plain text only — resumarsh rejects tool-call markup and similar machine syntax in
  any field.
- Visibility (`update_profile.visibility`): `private` (owner and share links),
  `unlisted` (anyone with the URL), `public` (listed). Never change it unasked.

For drafting new content from a repository, use `investigate-repo` then
`draft-claims`.
