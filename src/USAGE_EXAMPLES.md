# Usage Examples for NewsAPI MCP Server

This document provides concrete examples of how to use the NewsAPI MCP server with Claude.

## Example Queries

### Mexican Politics
```
What are the top political headlines in Mexico right now?
```

**Suggested tool usage:**
```json
{
  "name": "get_top_headlines",
  "arguments": {
    "country": "mx",
    "category": "general",
    "query": "political OR politics OR government"
  }
}
```

---

### Technology Sector News
```
How is the technology sector doing? Get me the latest tech news from the US.
```

**Suggested tool usage:**
```json
{
  "name": "get_top_headlines",
  "arguments": {
    "country": "us",
    "category": "technology"
  }
}
```

---

### Mexican Sports
```
Show me the latest sports headlines from Mexico
```

**Suggested tool usage:**
```json
{
  "name": "get_top_headlines",
  "arguments": {
    "country": "mx",
    "category": "sports"
  }
}
```

---

### AI News from Specific Sources
```
Search for recent articles about AI from technology publications in the last week
```

**Suggested tool usage:**
```json
{
  "name": "search_everything",
  "arguments": {
    "query": "artificial intelligence OR AI",
    "domains": ["techcrunch.com", "wired.com", "theverge.com"],
    "from_date": "2025-01-20",
    "sort_by": "publishedAt"
  }
}
```

---

### Business News in Spanish
```
Find me business news in Spanish from Spanish-speaking countries
```

**Suggested tool usage:**
```json
{
  "name": "list_sources",
  "arguments": {
    "category": "business",
    "language": "es",
    "country": "mx"
  }
}
```

Then use those source IDs with `get_top_headlines`.

---

### Bitcoin News Excluding Some Domains
```
Show me recent Bitcoin news, but exclude Bloomberg and Reuters
```

**Suggested tool usage:**
```json
{
  "name": "search_everything",
  "arguments": {
    "query": "bitcoin",
    "exclude_domains": ["bloomberg.com", "reuters.com"],
    "sort_by": "publishedAt",
    "page_size": 20
  }
}
```

---

### Specific Keyword Search
```
What's happening with climate change in science news?
```

**Suggested tool usage:**
```json
{
  "name": "get_top_headlines",
  "arguments": {
    "country": "us",
    "category": "science",
    "query": "climate change"
  }
}
```

---

### Health News Worldwide
```
Search for recent health articles about vaccines published in the last month
```

**Suggested tool usage:**
```json
{
  "name": "search_everything",
  "arguments": {
    "query": "vaccines OR vaccination",
    "language": "en",
    "from_date": "2025-01-01",
    "sort_by": "popularity",
    "page_size": 50
  }
}
```

---

## Advanced Search Examples

### Boolean Search
```
Search for articles about crypto but not Bitcoin, focusing on Ethereum and Litecoin
```
Query: `crypto AND (ethereum OR litecoin) NOT bitcoin`

### Exact Phrase
```
Find articles with the exact phrase "machine learning"
```
Query: `"machine learning"`

### Required Terms
```
Find articles that must mention both "climate" and "policy"
```
Query: `+climate +policy`

---

## Tips

1. **Use specific countries** - NewsAPI works best with specific country codes like "us", "mx", "uk"

2. **Combine tools** - First use `list_sources` to find relevant sources, then use those sources with `get_top_headlines`

3. **Date formats** - Always use ISO 8601 format (YYYY-MM-DD) for dates

4. **Rate limits** - Free tier: 100 requests/day, 100 requests/minute

5. **Categories** - Available: business, entertainment, general, health, science, sports, technology

6. **Languages** - Common codes: en, es, de, fr, it, pt, ar, he, zh

7. **Pagination** - Use `page` parameter to get more results (up to 100 per page)

---

## Common Country Codes

| Code | Country |
|------|---------|
| us | United States |
| mx | Mexico |
| uk | United Kingdom |
| ca | Canada |
| de | Germany |
| fr | France |
| es | Spain |
| it | Italy |
| br | Brazil |
| au | Australia |
| jp | Japan |
| cn | China |
| in | India |

---

## Support

For issues:
- Check [NewsAPI Documentation](https://newsapi.org/docs)
- Review [NewsAPI Status](https://newsapi.org/status)

