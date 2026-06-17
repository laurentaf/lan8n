# LAN8N — Automation capability for LAOS

Workflows, integrations, APIs, and webhooks.

## MCP Tools

- `health` — server health check
- `list_supported_operations` — capability catalog
- `list_workflow_templates` — available workflow blueprints
- `compose_workflow` — build a workflow from template + params
- `validate_workflow` — validate a workflow definition
- `export_workflow_json` — export as n8n-compatible JSON

## Setup

```bash
uv sync
uv run lan8n-server
```
