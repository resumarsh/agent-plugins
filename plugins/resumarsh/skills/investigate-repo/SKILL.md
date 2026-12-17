---
name: investigate-repo
description: Investigate one code repository (GitHub or local) and build a cited evidence ledger of what a specific person did in it — commits, pull requests, releases, artifacts, docs and papers. Use when the user wants to turn their work in a repo into résumé content, projects or resumarsh claims, or asks "what did I do in <repo>?". Produces evidence only; it never writes to resumarsh.
---

# Investigate a repository

You are building an **evidence ledger** for one person's work in one repository.
The ledger is the input to `draft-claims`. Nothing here writes to resumarsh.

⛔ **Evidence, not narrative.** Every line in the ledger must point at something a
stranger could open: a commit SHA, a PR or issue URL, a release, a file path at a
commit, a paper. If you cannot cite it, it does not go in the ledger. A claim
built on an uncited sentence is exactly what resumarsh exists to prevent.

## 1. Pin down who and what

Ask, if you do not already know:

- **The repository**: `owner/name`, a URL, or a local path.
- **The person's identities in it**: GitHub login(s) and every commit email they
  used (work and personal addresses differ; ask). Without these you cannot tell
  their commits from everyone else's.
- **Scope**: the whole history, or a date range (e.g. their tenure at a company).
- **Visibility**: if the repo is private or under an employer, confirm the person
  is allowed to describe it publicly. Default to describing *what they did*, never
  pasting code, secrets, customer names or internal URLs.

## 2. Gather, with the tools you have

Use whatever this session offers — a local clone, `git`, the `gh` CLI, or a GitHub
MCP server. Prefer primary sources. Typical reads (adapt to what is available):

| Signal | How | What to record |
|---|---|---|
| What the project is | `README*`, `docs/`, the repo description, topics | One sentence, cited to the README at a commit |
| Their commits | `git log --author=<email> --format='%h %ad %s' --date=short` for each identity; `git shortlog -sn` for share | Count, first and last date, the substantive ones (features, fixes, designs) by SHA |
| What they changed | `git log --author=… --stat` or `gh api repos/{o}/{r}/commits/{sha}` on the substantive commits | Areas touched (directories, components), not line counts |
| Pull requests | `gh pr list --author <login> --state all --json number,title,mergedAt,url`; review activity via `gh api` search `reviewed-by:<login>` | Authored vs reviewed, merged vs not, with URLs |
| Issues and design docs | `gh issue list --author <login>`; `docs/`, ADRs, RFCs they wrote (`git log --follow` on the file) | Decisions they drove, cited |
| Releases and artifacts | `gh release list`; tags; published packages (npm, PyPI, crates, container images) linked from the README | Versions they cut or shipped, with dates and URLs |
| Papers and write-ups | `*.pdf`, `*.tex`, `CITATION.cff`, arXiv/DOI links in README or docs | Title, venue, date, their author position |
| Outcomes | Benchmarks, metrics or incident notes **in the repo** | Only numbers that appear in a source, quoted with the source |

Read enough to be accurate, not everything: on a large repo, sample the person's
top commits and PRs by size and by touched area rather than reading every diff.

⚠ **Attribution traps.** Squash merges credit the merger, not the author — check
the PR author. Bots, `Co-authored-by` trailers, vendored code and mass reformat
commits distort counts. Pairing or team work belongs to the team: record it as
"contributed to", never "built".

## 3. Write the ledger

Return a Markdown ledger, newest first, in this shape:

```markdown
## Evidence ledger — owner/name (person: <login>, scope: <dates>)

Project: <one sentence> [README@<sha>](<url>)
Footprint: <n> commits <first>–<last>; <n> PRs authored (<m> merged); <n> reviews

| # | What (plain, specific) | Kind | When | Source | Confidence |
|---|---|---|---|---|---|
| 1 | Designed and implemented the X cache layer | built | 2024-03 | [PR #42](url), [a1b2c3d](url) | direct |
| 2 | Cut releases v2.0–v2.3 | shipped | 2024-05..09 | [releases](url) | direct |
| 3 | Reduced p95 latency of Y from 800 to 120 ms | outcome | 2024-04 | [bench.md@sha](url) | direct |
| 4 | Likely owned on-call tooling (most commits under ops/) | inferred | 2023 | [shortlog](url) | **inferred — confirm** |

Gaps: <what you could not verify and why>
Not included: <private or sensitive things deliberately left out>
```

- **Kind**: built · shipped · authored (docs/papers) · led (decisions, reviews) ·
  maintained · outcome.
- **Confidence**: `direct` (the source says it) or `inferred` (you concluded it).
  Every `inferred` row is a question for the person, not a fact.
- Keep each "What" under ~15 words, past tense, no adjectives that the source does
  not support ("high-performance", "massive", "critical").

## 4. Hand off

Show the ledger, ask the person to correct anything wrong and to confirm or drop
each `inferred` row, then offer `draft-claims` to turn it into résumé bullets,
projects and claims.
