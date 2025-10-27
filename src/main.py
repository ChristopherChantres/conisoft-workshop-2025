"""
MCP Server for NewsAPI Integration

This server provides access to news articles via NewsAPI endpoints:
- Top Headlines: Get breaking news headlines
- Sources: Get available news sources
- Everything: Search through all articles
"""

import asyncio
import sys

import httpx
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import ServerCapabilities
import mcp.types as types

from config import validate_api_key
from api import fetch_top_headlines, fetch_sources, search_everything
from formatters import (
    format_headlines_result,
    format_sources_result,
    format_articles_result,
)
from tools import get_tool_schemas

# Initialize the MCP server
app = Server("news-api")


@app.list_tools()
async def handle_list_tools() -> list:
    """List available tools."""
    return get_tool_schemas()


@app.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent]:
    """Handle tool calls."""
    
    try:
        if name == "get_top_headlines":
            result = await fetch_top_headlines(
                country=arguments.get("country"),
                category=arguments.get("category"),
                page_size=arguments.get("page_size", 20),
                page=arguments.get("page", 1),
                sources=arguments.get("sources"),
                query=arguments.get("query"),
            )
            return [types.TextContent(
                type="text",
                text=f"Successfully fetched {result.get('totalResults', 0)} headlines.\n\n" +
                     format_headlines_result(result)
            )]
        
        elif name == "list_sources":
            result = await fetch_sources(
                category=arguments.get("category"),
                language=arguments.get("language"),
                country=arguments.get("country"),
            )
            return [types.TextContent(
                type="text",
                text=f"Found {len(result.get('sources', []))} news sources.\n\n" +
                     format_sources_result(result)
            )]
        
        elif name == "search_everything":
            result = await search_everything(
                query=arguments.get("query"),
                search_in=arguments.get("search_in"),
                sources=arguments.get("sources"),
                domains=arguments.get("domains"),
                exclude_domains=arguments.get("exclude_domains"),
                from_date=arguments.get("from_date"),
                to_date=arguments.get("to_date"),
                language=arguments.get("language"),
                sort_by=arguments.get("sort_by", "publishedAt"),
                page_size=arguments.get("page_size", 100),
                page=arguments.get("page", 1),
            )
            return [types.TextContent(
                type="text",
                text=f"Found {result.get('totalResults', 0)} articles.\n\n" +
                     format_articles_result(result)
            )]
        
        else:
            raise Exception(f"Unknown tool: {name}")
    
    except httpx.HTTPStatusError as e:
        error_detail = "Unknown error"
        try:
            error_detail = e.response.json().get("message", "Unknown error")
        except:
            pass
        
        raise Exception(
            f"NewsAPI error ({e.response.status_code}): {error_detail}"
        )
    
    except Exception as e:
        raise Exception(
            f"Error calling tool '{name}': {str(e)}"
        )


async def main():
    """Main entry point for the MCP server."""
    # Validate API key on startup
    try:
        validate_api_key()
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Run the server using stdio
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="news-api",
                server_version="0.1.0",
                capabilities=ServerCapabilities(),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())
