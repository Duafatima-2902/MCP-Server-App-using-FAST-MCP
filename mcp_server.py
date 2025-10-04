#!/usr/bin/env python3
"""
Simple MCP Server for FastAPI integration
"""

import asyncio
import json
import httpx
from typing import Any, Dict
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolResult,
    ListToolsResult,
    Tool,
    TextContent,
)

# FastAPI app URL
FASTAPI_URL = "http://localhost:8000"

class SimpleMCPServer:
    def __init__(self):
        self.server = Server("simple-fastapi-mcp")
        self.client = httpx.AsyncClient()
        self._setup_handlers()
    
    def _setup_handlers(self):
        @self.server.list_tools()
        async def list_tools() -> ListToolsResult:
            """List available tools"""
            tools = [
                Tool(
                    name="say_hello",
                    description="Call the FastAPI /hello endpoint and return the response",
                    inputSchema={
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                )
            ]
            return ListToolsResult(tools=tools)

        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
            """Handle tool calls"""
            if name == "say_hello":
                try:
                    response = await self.client.get(f"{FASTAPI_URL}/hello")
                    result = response.json()
                    return CallToolResult(
                        content=[TextContent(type="text", text=json.dumps(result, indent=2))]
                    )
                except Exception as e:
                    return CallToolResult(
                        content=[TextContent(type="text", text=f"Error: {str(e)}")]
                    )
            else:
                return CallToolResult(
                    content=[TextContent(type="text", text=f"Unknown tool: {name}")]
                )

    async def run(self):
        """Run the MCP server"""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )

async def main():
    """Main entry point"""
    server = SimpleMCPServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())