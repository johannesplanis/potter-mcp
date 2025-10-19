"""Main MCP server for Potter API."""

import asyncio
from typing import Any, Sequence
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolRequest, ListToolsRequest, Tool, TextContent, ImageContent, EmbeddedResource
from .tools import PotterTools


class PotterMCPServer:
    """MCP server for Potter API integration."""
    
    def __init__(self):
        self.server = Server("potter-mcp-server")
        self.tools = PotterTools()
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Set up MCP request handlers."""
        
        @self.server.list_tools()
        async def handle_list_tools() -> list[Tool]:
            """List available tools."""
            return self.tools.get_tool_definitions()
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: dict[str, Any] | None) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
            """Handle tool calls."""
            if arguments is None:
                arguments = {}
            
            if name == "find_spells_by_effect":
                effect = arguments.get("effect", "")
                return await self.tools.find_spells_by_effect(effect)
            
            elif name == "get_character_details":
                char_name = arguments.get("name", "")
                return await self.tools.get_character_details(char_name)
            
            elif name == "list_all_spells":
                return await self.tools.list_all_spells()
            
            else:
                raise ValueError(f"Unknown tool: {name}")
    
    async def run(self):
        """Run the MCP server."""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="potter-mcp-server",
                    server_version="0.1.0",
                    capabilities=self.server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities={},
                    ),
                ),
            )


def main():
    """Main entry point."""
    server = PotterMCPServer()
    asyncio.run(server.run())


if __name__ == "__main__":
    main()
