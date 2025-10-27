"""
Tool schema definitions for the MCP server.
"""

from mcp.types import Tool


def get_tool_schemas() -> list[Tool]:
    """Return list of tool schemas."""
    return [
        Tool(
            name="get_top_headlines",
            description="Get top and breaking news headlines for a specific country and category.",
            inputSchema={
                "type": "object",
                "properties": {
                    "country": {
                        "type": "string",
                        "description": "2-letter country code (e.g., 'us', 'mx', 'uk', 'de', 'fr')",
                        "examples": ["us", "mx", "uk", "de", "fr"],
                    },
                    "category": {
                        "type": "string",
                        "description": "Category filter: business, entertainment, general, health, science, sports, technology",
                        "enum": ["business", "entertainment", "general", "health", "science", "sports", "technology"],
                    },
                    "page_size": {
                        "type": "integer",
                        "description": "Number of results to return per page (default: 20, max: 100)",
                        "default": 20,
                        "minimum": 1,
                        "maximum": 100,
                    },
                    "page": {
                        "type": "integer",
                        "description": "Page number (default: 1)",
                        "default": 1,
                        "minimum": 1,
                    },
                    "query": {
                        "type": "string",
                        "description": "Keywords or phrases to search for",
                    },
                },
                "required": ["country"],
            },
        ),
        Tool(
            name="list_sources",
            description="Get available news sources by category, language, and country.",
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Category filter",
                        "enum": ["business", "entertainment", "general", "health", "science", "sports", "technology"],
                    },
                    "language": {
                        "type": "string",
                        "description": "Language code (e.g., 'en', 'es', 'de', 'fr')",
                        "examples": ["en", "es", "de", "fr"],
                    },
                    "country": {
                        "type": "string",
                        "description": "2-letter country code (e.g., 'us', 'mx', 'uk')",
                        "examples": ["us", "mx", "uk"],
                    },
                },
                "required": ["category", "language", "country"],
            },
        ),
        Tool(
            name="search_everything",
            description="Search through millions of articles from news sources worldwide.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Keywords or phrases to search. Supports advanced search with +, -, quotes, AND/OR/NOT.",
                    },
                    "search_in": {
                        "type": "string",
                        "description": "Fields to search: title, description, content (comma-separated)",
                    },
                    "sources": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Source IDs (max 20)",
                    },
                    "domains": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Domains to search (e.g., bbc.co.uk, techcrunch.com)",
                    },
                    "exclude_domains": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Domains to exclude",
                    },
                    "from_date": {
                        "type": "string",
                        "description": "Oldest article date in ISO 8601 format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)",
                    },
                    "to_date": {
                        "type": "string",
                        "description": "Newest article date in ISO 8601 format",
                    },
                    "language": {
                        "type": "string",
                        "description": "Language code (en, es, de, fr, etc.)",
                    },
                    "sort_by": {
                        "type": "string",
                        "description": "Sort order: relevancy, popularity, publishedAt",
                        "enum": ["relevancy", "popularity", "publishedAt"],
                        "default": "publishedAt",
                    },
                    "page_size": {
                        "type": "integer",
                        "description": "Results per page (default: 100, max: 100)",
                        "default": 100,
                        "minimum": 1,
                        "maximum": 100,
                    },
                    "page": {
                        "type": "integer",
                        "description": "Page number",
                        "default": 1,
                        "minimum": 1,
                    },
                },
                "required": ["query"],
            },
        ),
    ]

