# Connect your AI client to Pivlu

Use the public, read-only Streamable HTTP server at `https://pivlu.com/mcp`.
Each client authorizes separately through Pivlu's browser sign-in. Merge the
example entry into your current configuration to keep any other servers. For a
copy of the configuration files when you installed the skill on its own, open
the [Pivlu skills repository](https://github.com/pivlu-ai/pivlu-skills).

To make a lookup without signing in, use the [trial instructions](market.md).
For an authenticated smoke test, ask your assistant to search Pivlu for an
iOS habit tracker in the United States and return the fields and date the
tool supplies.

## Claude Code

Run the [setup script](../../../configs/claude-code.sh) from the repository root,
or configure user scope directly.

```sh
claude mcp add --transport http --scope user pivlu https://pivlu.com/mcp
```

In a Claude Code session, open `/mcp`, select Pivlu, and authenticate. To share
the connection with a project, merge the repository's [.mcp.json](../../../.mcp.json)
into the root of that project and approve the server in Claude Code. Use
`claude mcp list` to check registered servers. [Claude Code MCP guide](https://code.claude.com/docs/en/mcp)

As a bundled skill and MCP connector, Pivlu can also be installed from its
Claude Code marketplace. Run `/plugin install pivlu --marketplace pivlu-ai/pivlu-skills`
in a current Claude Code session, or use these terminal commands.

```sh
claude plugin marketplace add pivlu-ai/pivlu-skills
claude plugin install pivlu@pivlu-skills
```

For a local clone, run `claude plugin marketplace add ./pivlu-skills` from
the clone's parent directory and then install the same plugin.

In a new session, run `/mcp` to authorize the plugin-managed connection.
Use either the bundled server or the standalone setup to avoid duplicate tool
entries. [Claude Code marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace)

## Claude Desktop

Open **Customize → Connectors → Add → Add custom connector**, name it
`Pivlu`, and paste `https://pivlu.com/mcp`. Choose **Register automatically**
if the OAuth client option is offered. Add the connector, select **Connect**,
and follow the browser consent prompt. If the custom connector control is
unavailable in an organization-managed client, check with the organization owner.
[Claude custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)

If you use the local `claude_desktop_config.json` workflow, merge the
[Claude Desktop config](../../../configs/claude-desktop.json) using
**Settings → Developer → Edit Config**. This option runs the version-pinned
`mcp-remote` bridge via `npx`, so Node.js and npm must be on the desktop
application's executable path. Quit Claude Desktop fully, reopen it, and
complete the bridge's browser authorization when requested.
[Claude local MCP guide](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop) ·
[Bridge documentation](https://github.com/punkpeye/mcp-remote)

## Cursor

Merge the [Cursor config](../../../configs/cursor-mcp.json) into
`.cursor/mcp.json` for the workspace or `~/.cursor/mcp.json` for your user.
In Cursor's MCP settings, enable `pivlu`, select **Connect** if prompted, and
confirm its tools appear in Agent mode.
[Cursor MCP guide](https://prod.cursor.com/docs/mcp)

Cursor also supports the packaged plugin in this repository. In a team with
marketplace management access, choose **Import from Repo** and use
`https://github.com/pivlu-ai/pivlu-skills`. The marketplace exposes the
`pivlu` plugin with the skill and the remote connection.
[Cursor Plugins guide](https://prod.cursor.com/docs/plugins)

## OpenAI Codex CLI

```sh
codex mcp add pivlu --url https://pivlu.com/mcp
codex mcp login pivlu
```

Alternatively, merge the [Codex TOML table](../../../configs/codex-config.toml)
into `~/.codex/config.toml` and run the login command. Check the registration
with `codex mcp list` and the connection with `/mcp` in a Codex session.
[Codex MCP guide](https://developers.openai.com/codex/mcp)

## Gemini CLI

```sh
gemini mcp add --transport http pivlu https://pivlu.com/mcp
```

The command uses project scope by default. To configure it for all projects,
add `--scope user` or merge the [Gemini CLI config](../../../configs/gemini-cli-settings.json)
into `~/.gemini/settings.json`. The Streamable HTTP field is `httpUrl`.
Run `/mcp auth pivlu` in a Gemini CLI session. After authorization,
`/mcp reload` refreshes discovery and `/mcp list` shows available tools.
[Gemini CLI MCP guide](https://geminicli.com/docs/tools/mcp-server/)

## TRAE

Open **Settings → MCP → Add → Add manually → Raw configuration (JSON)**.
Merge the [TRAE config](../../../configs/trae-mcp.json), confirm the entry, and
complete its OAuth prompt. For a project, enable workspace MCP support and
merge the same JSON into `.trae/mcp.json` in a trusted project. Use a current
TRAE build with remote MCP OAuth support. In a custom agent, confirm you have
enabled the Pivlu server for that agent.
[TRAE configuration guide](https://docs.trae.cn/ide_add-mcp-servers) ·
[TRAE OAuth changelog](https://docs.trae.cn/ide_changelog)

## Kimi Code CLI

Use the [Kimi config](../../../configs/kimi-mcp.md) for the Kimi Code CLI.
Merge the entry into `~/.kimi-code/mcp.json` for all projects or
`.kimi-code/mcp.json` for a workspace. Start a new session after
editing. Run `/mcp-config login pivlu`, finish the browser authorization, and use
`/mcp` to check status. In current Kimi Code versions, `/mcp-config` also
lets you add a remote URL through the terminal interface.
[Kimi Code MCP guide](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/mcp.html)

## Windsurf

In the Cascade panel, use **MCPs → Open MCP config file**. Merge the
[Windsurf config](../../../configs/windsurf-mcp.json) using `serverUrl`,
save, and refresh the MCP list. Enable Pivlu and complete the browser sign-in
when prompted. Use the config file the application opens for your version.

In Devin Desktop with the Devin Local agent, open **Customize → MCPs** and
choose your scope. Devin Local uses a `url` field. Run the following in Devin
CLI to add the connection for your user, then complete authorization in the
client.

```sh
devin mcp add -s user pivlu https://pivlu.com/mcp
devin mcp login pivlu
```

[Devin Local MCP configuration](https://docs.devin.ai/cli/extensibility/mcp/configuration) ·
[Devin Desktop MCP controls](https://docs.devin.ai/desktop/devin-local/customizations)

## Cline

In the Cline panel, open **MCP Servers → Configure → Configure MCP Servers**
and merge the [Cline config](../../../configs/cline-mcp.json) into
`cline_mcp_settings.json`. You can also use **Remote Servers** to add the
URL with the **Streamable HTTP** transport. In the Cline CLI, run `cline mcp`
and select **Authorize OAuth** to start or repeat browser authorization.
Cline's JSON uses `streamableHttp` and the sample keeps per-tool approval enabled.
[Cline MCP guide](https://github.com/cline/cline/blob/main/docs/mcp/mcp-overview.mdx)

## VS Code Copilot

For the current Copilot harness, run **Chat: Open Customizations** from a
Copilot chat, open **MCP Servers → Add Server**, choose HTTP, and enter the public
URL. Choose **Global → Copilot Global** for this user. You can merge this
version into `~/.copilot/mcp-config.json` when using the default Copilot
configuration directory.

```json
{
  "mcpServers": {
    "pivlu": {
      "type": "http",
      "url": "https://pivlu.com/mcp"
    }
  }
}
```

For editor-managed MCP, merge the [VS Code config](../../../configs/vscode-mcp.json)
into `.vscode/mcp.json` for the workspace or use **MCP: Open User Configuration**
for the profile. The editor-managed format uses `servers`. Approve the
server when prompted, then authenticate in the browser and confirm its tools
appear in chat. If the editor-managed entry is missing from a Copilot
session, use the Copilot-native configuration above.
[VS Code MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Authorization is requested or the MCP URL responds with HTTP 401 | Select the client's login or authenticate action and approve Pivlu in the browser. The HTTP status before authorization is expected. |
| Tools fail to appear after sign-in | Refresh server discovery, enable the server for the active agent, and reopen the session. Check workspace trust and organization MCP policy. |
| The client attempts a legacy SSE connection | Select Streamable HTTP. Check the client-specific keys in the sample, especially Gemini's `httpUrl` and Cline's `streamableHttp`. |
| OAuth times out | Start authorization from the same client again. If the terminal runs remotely, follow the client's supported remote callback flow. |
| The desktop bridge cannot start | Check that `npx` works in the desktop application's environment. Where supported, use the native remote connector in Customize → Connectors. |
| A previous authorization stopped working | Disconnect or sign out of Pivlu in the client's MCP settings, then authorize it again. |
| The trial returns HTTP 429 | Wait for the daily trial quota to reset or use the free OAuth MCP connection. |
