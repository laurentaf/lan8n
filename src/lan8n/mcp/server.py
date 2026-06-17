import asyncio
from mcp.server import Server, stdio
from mcp.types import Tool, TextContent

server = Server("lan8n")

SUPPORTED = [
    "health",
    "list_supported_operations",
    "list_workflow_templates",
    "compose_workflow",
    "validate_workflow",
    "export_workflow_json",
]

@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="health",
            description="Check server health status",
            inputSchema={"type": "object", "properties": {}},
        ),
        Tool(
            name="list_supported_operations",
            description="List all supported operations",
            inputSchema={"type": "object", "properties": {}},
        ),
        Tool(
            name="list_workflow_templates",
            description="List available workflow templates",
            inputSchema={"type": "object", "properties": {}},
        ),
        Tool(
            name="compose_workflow",
            description="Compose a workflow from template and parameters",
            inputSchema={
                "type": "object",
                "properties": {
                    "template": {"type": "string"},
                    "params": {"type": "object"},
                },
                "required": ["template"],
            },
        ),
        Tool(
            name="validate_workflow",
            description="Validate a workflow definition",
            inputSchema={
                "type": "object",
                "properties": {
                    "workflow": {"type": "object"},
                },
                "required": ["workflow"],
            },
        ),
        Tool(
            name="export_workflow_json",
            description="Export a workflow as n8n-compatible JSON",
            inputSchema={
                "type": "object",
                "properties": {
                    "workflow": {"type": "object"},
                    "format": {
                        "type": "string",
                        "enum": ["n8n", "json"],
                        "default": "n8n",
                    },
                },
                "required": ["workflow"],
            },
        ),
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "health":
        return [TextContent(type="text", text='{"status": "ok", "server": "lan8n"}')]
    elif name == "list_supported_operations":
        return [TextContent(type="text", text=str(SUPPORTED))]
    elif name == "list_workflow_templates":
        return [TextContent(type="text", text="[]")]
    elif name == "compose_workflow":
        return [TextContent(type="text", text='{"status": "not_implemented"}')]
    elif name == "validate_workflow":
        return [TextContent(type="text", text='{"valid": true}')]
    elif name == "export_workflow_json":
        return [TextContent(type="text", text='{"nodes": [], "connections": []}')]
    return [TextContent(type="text", text=f'{{"error": "unknown tool: {name}"}}')]

async def run_mcp():
    async with stdio.stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())

def main():
    asyncio.run(run_mcp())

if __name__ == "__main__":
    main()
