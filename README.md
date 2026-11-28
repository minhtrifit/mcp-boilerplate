## MCP Server Endpoint

After starting the MCP Server, it will be available at:

| Environment | URL                           |
| ----------- | ----------------------------- |
| Local       | `http://localhost:8080/mcp`   |
| Docker      | `http://localhost:8080/mcp`   |
| Production  | `https://your-domain.com/mcp` |

### Endpoint Configuration

The MCP endpoint is configured through environment variables:

```env
MCP_HOST=0.0.0.0
MCP_PORT=8080
MCP_TRANSPORT=streamable-http
```

### Connection Information

| Property     | Value             |
| ------------ | ----------------- |
| Transport    | Streamable HTTP   |
| Endpoint     | `/mcp`            |
| HTTP Method  | POST, GET, DELETE |
| Default Port | 8080              |

### Test Connection

You can use MCP Inspector to connect to the server:

```bash
npx @modelcontextprotocol/inspector
```

Connection URL:

```text
http://localhost:8080/mcp
```

## Claude Desktop Integration

You can connect MCP Boilerplate to Claude Desktop using `mcp-remote`.

### 1. Requirements

Make sure Node.js and npm are installed:

```bash
node -v
npm -v
```

### 2. Start MCP Server

Run the MCP Server locally or using Docker Compose:

```bash
docker compose up -d --build
```

MCP Endpoint:

```text
http://localhost:8080/mcp
```

### 3. Configure Claude Desktop

Open Claude Desktop configuration file:

**Windows:**

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Or open it using PowerShell:

```powershell
notepad "$env:APPDATA\Claude\claude_desktop_config.json"
```

Add the following configuration:

```json
{
  "mcpServers": {
    "mcp-boilerplate": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "http://localhost:8080/mcp", "--allow-http"]
    }
  }
}
```

If you already have other MCP servers configured, add `mcp-boilerplate` inside the existing `mcpServers` object instead of replacing the entire configuration.

### 4. Restart Claude Desktop

1. Save `claude_desktop_config.json`.
2. Completely close Claude Desktop.
3. Open Claude Desktop again.
4. Navigate to Settings → Developer.
5. Verify that `mcp-boilerplate` is connected.

### 5. Test Connection

Try asking Claude:

```text
Use the mcp-boilerplate hello tool with name = "World".
```

Expected response:

```text
Hello World! Welcome to MCP Boilerplate.
```

### 6. Troubleshooting

If Claude Desktop cannot connect:

- Make sure the MCP Server is running.
- Verify that `http://localhost:8080/mcp` is accessible.
- Check that Node.js and npm are installed.
- Make sure `mcp-remote` can be executed through `npx`.
- Check Claude Desktop logs.

Claude Desktop logs location on Windows:

```text
%APPDATA%\Claude\logs\
```

**Note:**

- `mcp-remote` bridges Claude Desktop's STDIO connection to the MCP Server's Streamable HTTP endpoint.
- `--allow-http` is used for local development over HTTP.
- For production deployments, use HTTPS instead of HTTP.
