# Integrate Tiger Cloud with an AI agent via Tiger CLI + MCP

MLH Global Hack Week: Open Source Week — *Integrate Tiger Cloud with your AI Agent with the Tiger CLI and MCP*.

## Setup

```bash
brew install timescale/tap/tiger-cli     # tiger v0.30.0
tiger auth login --project-id pqvvz8h5us # OAuth in browser -> project selected
tiger db save-password pqapmwanqg        # store the tsdbadmin password in the keychain
```

`tiger mcp install vscode` needs the `code` CLI on PATH, which is not installed here, so the
VS Code server entry was written directly — it is exactly what the installer generates:

```json
{
  "servers": {
    "tiger": {
      "type": "stdio",
      "command": "/opt/homebrew/bin/tiger",
      "args": ["mcp", "start"]
    }
  }
}
```

## Proof: a real MCP client calling Tiger

[`mcp_demo.py`](mcp_demo.py) speaks JSON-RPC over stdio to `tiger mcp start` — the same transport
VS Code, Cursor, Claude Code and Codex use.

```
$ python3 mcp_demo.py
initialized: tiger 0.30.0
MCP tools: 21 -> db_extensions_list, db_query, db_schema, feedback, get_context, search_docs, service_create, service_delete ...
db_query -> 565.471125ms
    ['sensor-01', '71', '23.09']
    ['sensor-02', '148', '22.80']
    ['sensor-03', '70', '23.52']
```

The agent never touched psql: it called the `db_query` MCP tool with
`{"service_id":"pqapmwanqg","query":"SELECT device_id, count(*) … FROM metrics GROUP BY device_id"}`
and got back `structuredContent.result_sets[0].rows`.

![MCP client calling db_query](screenshots/mcp-db-query.png)

The CLI path returns the same numbers, so both surfaces are live against the same service:

![tiger CLI service list and query](screenshots/tiger-cli.png)

## Tool surface exposed to the agent

| Category | Tools |
| --- | --- |
| Query | `db_query`, `db_schema`, `db_extensions_list` |
| Services | `service_list`, `service_get`, `service_create`, `service_fork`, `service_start`, `service_stop`, `service_resize`, `service_rename`, `service_update_password`, `service_delete` |
| Observability | `service_logs`, `service_metrics_available`, `service_metrics_series`, `service_metrics_details` |
| Knowledge | `search_docs`, `view_skill`, `get_context`, `feedback` |

Plus 10 MCP prompts (`setup-timescaledb-hypertables`, `find-hypertable-candidates`,
`timescaledb-hyperfunctions`, `pgvector-semantic-search`, …) that pre-wire common TimescaleDB tasks.
