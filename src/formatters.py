"""
Formatters for displaying API results.
"""


def format_headlines_result(result: dict) -> str:
    """Format headlines result for display."""
    articles = result.get("articles", [])
    if not articles:
        return "No headlines found."
    
    formatted = []
    for i, article in enumerate(articles[:10], 1):  # Show first 10
        source = article.get("source", {}).get("name", "Unknown")
        title = article.get("title", "No title")
        url = article.get("url", "")
        published_at = article.get("publishedAt", "")
        description = article.get("description", "")
        
        formatted.append(
            f"{i}. **{title}**\n"
            f"   Source: {source}\n"
            f"   Published: {published_at}\n"
            f"   Description: {description[:200]}...\n"
            f"   URL: {url}\n"
        )
    
    if len(articles) > 10:
        formatted.append(f"\n... and {len(articles) - 10} more articles")
    
    return "\n".join(formatted)


def format_sources_result(result: dict) -> str:
    """Format sources result for display."""
    sources = result.get("sources", [])
    if not sources:
        return "No sources found."
    
    formatted = []
    for source in sources:
        name = source.get("name", "Unknown")
        description = source.get("description", "")
        url = source.get("url", "")
        category = source.get("category", "")
        language = source.get("language", "")
        country = source.get("country", "")
        source_id = source.get("id", "")
        
        formatted.append(
            f"**{name}** ({source_id})\n"
            f"   Category: {category} | Language: {language} | Country: {country}\n"
            f"   Description: {description[:150]}...\n"
            f"   URL: {url}\n"
        )
    
    return "\n".join(formatted)


def format_articles_result(result: dict) -> str:
    """Format articles result for display."""
    articles = result.get("articles", [])
    if not articles:
        return "No articles found."
    
    formatted = []
    for i, article in enumerate(articles[:10], 1):  # Show first 10
        source = article.get("source", {}).get("name", "Unknown")
        title = article.get("title", "No title")
        author = article.get("author", "Unknown")
        url = article.get("url", "")
        published_at = article.get("publishedAt", "")
        description = article.get("description", "")
        
        formatted.append(
            f"{i}. **{title}**\n"
            f"   Source: {source} | Author: {author}\n"
            f"   Published: {published_at}\n"
            f"   Description: {description[:200]}...\n"
            f"   URL: {url}\n"
        )
    
    if len(articles) > 10:
        formatted.append(f"\n... and {len(articles) - 10} more articles")
    
    return "\n".join(formatted)

