# Campus AI Assistant and MCP

The optional assistant lets a user search campus reports and submit text-only reports through an authenticated MCP server. The core application can still run with the original Compose file.

## Bonus status

The repository includes the MCP server, a runtime-discovered tool-calling agent, bearer authentication, a Caddy HTTPS reverse proxy, Compose deployment, tests, and client configuration instructions. The agent supports OpenAI-compatible model APIs, including Google Gemini. A live public domain, Claude connector, Codex account, and recorded demo still require team-owned cloud and account credentials.

## Architecture

```mermaid
flowchart LR
    U[Campus user] --> W[Flask web application]
    W --> A[AI agent]
    A --> L[Gemini or OpenAI-compatible model API]
    A -->|Bearer + Streamable HTTP| M[Authenticated MCP server]
    M --> S[Application report services]
    W --> D[(PostgreSQL)]
    S --> D
    C[Claude custom connector] -->|HTTPS /mcp| R[Caddy reverse proxy]
    X[Codex MCP client] -->|HTTPS /mcp| R
    R --> M
```

The MCP service calls the application report service rather than connecting to PostgreSQL directly. The service uses the existing PostgreSQL data layer.

Architecture diagram: [bonus-ai-mcp.svg](architecture/bonus-ai-mcp.svg).

## Local setup

Prerequisites are Docker Desktop with Compose and the existing project environment. For Gemini, configure the OpenAI-compatible settings below and create a Gemini API key in Google AI Studio. Model requests may incur charges and send the request and relevant tool results to the provider. Use sample data for demonstrations.

1. Copy `.env.example` to `.env` if you do not already have one. Set the existing application values, `MCP_AGENT_TOKEN`, and at least one read or write MCP token. For Gemini, set:

   ```text
   LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
   LLM_API_KEY=<your Gemini API key>
   LLM_MODEL=gemini-helium
   ```

   Keep the key only in `.env`; never commit it or paste it into chat.
2. Start the local bonus stack.

   ```powershell
   docker compose -f compose.yaml -f compose.bonus.yaml up --build -d
   ```

3. Open `http://localhost:5000/assistant` if the default application port is in use. Submit a request such as “Find lost keys near the library, then show the details of the most recent match.”
4. The response displays the tool names, arguments, and outcomes. For a creation demonstration, explicitly provide the report type, item name, description, category, and location.
5. Stop the stack with `docker compose -f compose.yaml -f compose.bonus.yaml down`. This preserves the named database volume.

The MCP service runs at `http://mcp:8765/mcp` inside the Compose network. It is not published as a host port. Caddy publishes port 443 and proxies `/mcp` to the internal MCP container. For a standalone local process, install `requirements.txt` and `requirements-bonus.txt`, provide the existing application database environment, set `MCP_RESOURCE_URL`, and run `python -m app.mcp_server`. The default endpoint is `http://127.0.0.1:8765/mcp`.

## Tools

| Name | Type | Inputs |
| --- | --- | --- |
| `search_campus_reports` | Read | Optional strings `item_name`, `report_type`, `location`, `category`; integer `limit` from 1 to 50, default 10 |
| `get_campus_report` | Read | Positive integer `report_id` |
| `create_campus_report` | Write | Strings `item_name`, `description`, `category`, `location`, `report_type` |

Report types are Lost and Found. Categories are Electronics, Bags, Books & Stationery, Keys, ID Cards, Clothing, and Other. The server validates report fields using the application rules. The agent discovers the MCP tool schemas at runtime and returns tool results to the model until it receives a final response or reaches its iteration limit.

## Environment

| Variable | Purpose |
| --- | --- |
| `LLM_BASE_URL` | Optional OpenAI-compatible API endpoint; use Google's Gemini endpoint for Gemini |
| `LLM_API_KEY` | Credential for the configured compatible API, set locally |
| `LLM_MODEL` | Model name for the configured compatible API |
| `OPENAI_API_KEY` | Credential fallback when `LLM_BASE_URL` is unset |
| `OPENAI_MODEL` | Model name fallback when `LLM_MODEL` is unset |
| `MCP_URL` | Agent endpoint, set by the bonus Compose file |
| `MCP_HOST` | MCP bind address, defaults to loopback for a standalone process |
| `MCP_RESOURCE_URL` | Public or local MCP URL used as the resource identifier |
| `MCP_AGENT_TOKEN` | Bearer token used by the Flask AI agent |
| `MCP_READ_TOKEN` | Optional read-only demo token |
| `MCP_WRITE_TOKEN` | Optional read/write demo token |
| `MCP_API_TOKEN` | Legacy convenience token with read/write scopes |
| `MCP_API_TOKENS` | JSON map of token, `subject`, and `scopes` values |
| `MCP_DOMAIN` | Public DNS name used by Caddy |

Existing application and database variables remain documented in `.env.example`.

Example fixed tokens:

```text
MCP_AGENT_TOKEN=replace-with-random-write-token
MCP_READ_TOKEN=replace-with-random-read-token
MCP_WRITE_TOKEN=replace-with-random-write-token
MCP_RESOURCE_URL=https://mcp.example.edu/mcp
MCP_DOMAIN=mcp.example.edu
```

For multiple named principals, use `MCP_API_TOKENS`:

```text
MCP_API_TOKENS={"student-read":{"subject":"student-demo","scopes":["campus:read"]},"student-write":{"subject":"student-demo","scopes":["campus:read","campus:write"]}}
```

The MCP middleware rejects missing or invalid bearer credentials with HTTP 401. Read tokens can discover and run read tools. Write tools require `campus:write`. Every tool call is logged by tool name, token subject, and success/error status without logging the bearer token.

## Claude custom connector

1. Deploy with a valid domain, then open `https://mcp.example.edu/mcp`.
2. Add a custom connector and enter the full `/mcp` URL.
3. Add the fixed request header `Authorization` with value `Bearer <token>`.
4. Enable the connector and ask Claude to search, then show a report.
5. Use the read-only token for demonstrations. Use the write token only for an explicit creation task.

## Codex MCP client

```powershell
$env:MY_PROJECT_MCP_TOKEN="replace-with-token"
```

Add this to `~/.codex/config.toml`:

```toml
[mcp_servers.campus_lost_found]
url = "https://mcp.example.edu/mcp"
bearer_token_env_var = "MY_PROJECT_MCP_TOKEN"
```

Start Codex, run `/mcp`, confirm the three tools, and ask Codex to search campus reports.

## Remote deployment

Point a domain to the EC2 public address, allow only public TCP 80/443 and approved SSH TCP 22, keep PostgreSQL port 5432 unpublished, set the public `MCP_RESOURCE_URL` and `MCP_DOMAIN`, and start:

```powershell
docker compose -f compose.yaml -f compose.bonus.yaml up --build -d
```

Caddy obtains a valid certificate. Keep Docker's application database and MCP ports internal. If the EC2 public IP changes, update DNS or use an approved Elastic IP.

## Authentication demonstration

Test a valid request:

```bash
curl -i https://mcp.example.edu/mcp \
  -H "Authorization: Bearer $MY_PROJECT_MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

Test rejection by omitting or changing the bearer token:

```bash
curl -i https://mcp.example.edu/mcp
```

It must return HTTP 401.

## Troubleshooting

- If the assistant says it is unavailable, check that the API key matches the configured provider, the model name is supported, and the MCP container has started.
- Use `docker compose -f compose.yaml -f compose.bonus.yaml logs app mcp` to inspect local service errors.
- If there are no matches, create sample reports through the normal report form first.
- If Docker reports a missing MCP token, set `MCP_AGENT_TOKEN` and a server token in `.env`.
- If Caddy cannot obtain a certificate, verify DNS, public port 443, and that `MCP_DOMAIN` is the exact public hostname.
- If Claude or Codex cannot connect, confirm `/mcp`, HTTPS on port 443, and the `Authorization: Bearer <token>` credential.
- If Docker cannot connect to its engine, start Docker Desktop and retry.

## Verification

With both requirements files installed, run the service tests from the repository root.

```powershell
python -m unittest discover -s tests -p test_bonus_service.py
```

The service tests use mocked database operations and verify read/write token scopes. Before submission, verify one local Streamable HTTP round trip, Docker startup, a two-step app-agent task, and all three clients with real credentials.

## Submission checklist

Repository source is complete for local and HTTPS deployment. Before submission, the team must provide and verify: the public domain and DNS, valid HTTPS certificate, EC2 or approved hosting, Claude and Codex access, and a demo video showing the app agent, Claude, Codex, a multi-step tool sequence, and a 401 rejection.
