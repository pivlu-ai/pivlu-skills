# Kimi Code CLI

Merge this object into `~/.kimi-code/mcp.json` for all projects, or into
`.kimi-code/mcp.json` for the current project.

```json
{
  "mcpServers": {
    "pivlu": {
      "url": "https://pivlu.com/mcp"
    }
  }
}
```

In the Kimi Code interface, run `/mcp-config login pivlu` and authorize in the browser.
Open a new session after editing JSON and run `/mcp` to check the connection.
See the [Kimi Code MCP guide](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/mcp.html).
