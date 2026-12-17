# ChatGPT

ChatGPT connects to remote MCP servers as custom connectors. Availability depends on
your plan and on whether custom connectors (developer mode) are enabled for your
workspace; check OpenAI's current help pages if the steps below differ.

1. In ChatGPT, open **Settings ▸ Connectors** (or **Apps & Connectors**) and add a
   custom connector.
2. Server URL: `https://resumarsh.com/api/mcp`. Authentication: **OAuth**. resumarsh
   publishes its OAuth discovery documents and registers the client automatically.
3. Sign in to resumarsh when prompted. The connection is scoped to the profile you own.

To give ChatGPT the same working rules as the Claude Code plugin, paste the relevant
skill from [`plugins/resumarsh/skills/`](../../plugins/resumarsh/skills/) into the
conversation or a project's instructions — start with
[`AGENTS.md`](../../AGENTS.md).
