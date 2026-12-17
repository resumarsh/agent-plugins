---
name: draft-claims
description: Turn a cited evidence ledger (from investigate-repo, or evidence the user pastes) into concise, reviewable resumarsh content — claim statements with evidence, a project write-up and résumé bullets — and, only after the person approves each item, write the approved résumé and project parts through the resumarsh MCP tools. Use when the user wants claims, bullets or a project page drafted from their work.
---

# Draft claims from evidence

Input: an evidence ledger (see `investigate-repo`) or sources the person gives you.
Output: drafts the person reviews **item by item**, then writes for what they approve.

⛔ **Never invent.** No number, scope, title, team size, outcome or date that is not
in the evidence. If a claim would be stronger with a metric you do not have, ask for
it or leave it out. resumarsh seals claims; a sealed invention is a permanent lie
with a timestamp on it.

⛔ **Nothing is sealed by you.** Sealing, attesting and sharing are the owner's acts,
done in the resumarsh console. You draft and, with approval, write drafts.

## 1. Draft claims

A resumarsh **claim** is one plain-language statement about what the person did,
plus the evidence that supports it (`prose` + `evidence` references, where a
reference may be any absolute URL — a commit, PR, release or paper).

Write each claim to these rules:

- **One fact per claim.** Split "built X and led Y" into two.
- **Specific and bounded:** what, where, when. "Designed the payment retry service
  at Acme (2024)" — not "Expert in distributed systems".
- **Their part only.** "Contributed to" for shared work; "built", "led", "designed"
  only where the ledger shows they did it.
- **Short:** aim for ≤ 25 words. Past tense for finished work.
- **Cited:** at least one evidence URL, ideally the most direct one.
- **Honest confidence:** carry `inferred` rows forward only after the person has
  confirmed them, and say so.

Present the drafts as a numbered table the person can edit in reply:

```markdown
| # | Claim | Evidence | Notes |
|---|---|---|---|
| 1 | Designed and shipped the X cache layer in owner/name (2024). | [PR #42](url) | direct |
```

Then walk the list: for each, **keep / edit / merge / split / drop**. Do not move on
until each item has a decision.

## 2. Draft the project and the bullets

From the same evidence, draft:

- **A project** (`upsert_project`): `slug`, `name`, `tagline` (one line), `role`,
  `summary` (2–3 sentences for the card), `story` (a short narrative that stays
  inside the evidence), `tech` (only technologies visible in the repo). Draft it
  with `published: false`; publishing is the owner's call.
- **Résumé bullets** for the matching role (`set_event_items`): 2–5 bullets in the
  person's voice, each traceable to a claim above.

## 3. Write what was approved

Only after explicit approval of each item:

1. `get_resume` first — always — to see the current state and exact section and
   event titles. Match titles exactly; `upsert_event` and `set_event_items` key on
   them.
2. `export_profile` before any replacement, and keep the JSON; it restores through
   `bff profile import` if anything goes wrong.
3. `upsert_project` for the project (`published: false` unless the owner said
   publish).
4. `set_event_items` **replaces all bullets** of an event: send the event's
   complete bullet list — existing bullets the person kept plus the new ones — never
   only the new ones.
5. Report exactly what you wrote and where to review it.

⚠ resumarsh rejects text containing tool-call markup or similar machine syntax
(`prose.Check`). Write plain prose; do not paste raw tool output into fields.

## 4. Claims and seals — in the console, for now

The resumarsh MCP server does not yet expose claim tools. Hand the approved claims
to the person as a ready-to-paste list (claim text + evidence URLs) and point them
to **resumarsh.com/console/claims** to create, review and seal them. Remind them:

- Sealing freezes the claim's exact text and evidence and signs it; it cannot be
  edited afterwards, only retracted.
- A claim whose terms are not grounded is sealed only with their explicit
  acknowledgement and shows as `sealed_ungrounded` to verifiers — that is honest,
  not a failure.

For a **prior-inventions schedule** (things they built before a new job), the
projects you wrote are the raw material; they assemble and seal the schedule at
**resumarsh.com/console/inventions** when that feature is enabled for them.
