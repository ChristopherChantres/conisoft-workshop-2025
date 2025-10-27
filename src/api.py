"""
NewsAPI client functions for fetching data.
"""

import httpx
from typing import Optional, List

from config import NEWS_API_KEY, NEWS_API_BASE_URL, validate_api_key


async def fetch_top_headlines(
    country: str,
    category: Optional[str] = None,
    page_size: int = 20,
    page: int = 1,
    sources: Optional[List[str]] = None,
    query: Optional[str] = None,
) -> dict:
    """
    Fetch top headlines from NewsAPI.
    
    Args:
        country: 2-letter country code (e.g., 'us', 'mx', 'uk')
        category: Category filter (business, entertainment, general, health, science, sports, technology)
        page_size: Number of results per page (default: 20, max: 100)
        page: Page number (default: 1)
        sources: Comma-separated source IDs (cannot be used with country/category)
        query: Search keywords
        
    Returns:
        Response dictionary from NewsAPI
    """
    validate_api_key()
    
    params = {
        "apiKey": NEWS_API_KEY,
        "country": country,
        "pageSize": page_size,
        "page": page,
    }
    
    if category:
        params["category"] = category
    if sources:
        params["sources"] = ",".join(sources)
    if query:
        params["q"] = query
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{NEWS_API_BASE_URL}/top-headlines",
            params=params,
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()


async def fetch_sources(
    category: str,
    language: str,
    country: str,
) -> dict:
    """
    Fetch available news sources from NewsAPI.
    
    Args:
        category: Category filter (business, entertainment, general, health, science, sports, technology)
        language: Language code (e.g., 'en', 'es', 'de', 'fr')
        country: 2-letter country code (e.g., 'us', 'mx', 'uk')
        
    Returns:
        Response dictionary from NewsAPI
    """
    validate_api_key()
    
    params = {
        "apiKey": NEWS_API_KEY,
        "category": category,
        "language": language,
        "country": country,
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{NEWS_API_BASE_URL}/top-headlines/sources",
            params=params,
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()


async def search_everything(
    query: str,
    search_in: Optional[str] = None,
    sources: Optional[List[str]] = None,
    domains: Optional[List[str]] = None,
    exclude_domains: Optional[List[str]] = None,
    from_date: Optional[str] = None,
    to_date: Optional[str] = None,
    language: Optional[str] = None,
    sort_by: str = "publishedAt",
    page_size: int = 100,
    page: int = 1,
) -> dict:
    """
    Search through all articles from NewsAPI.
    
    Args:
        query: Keywords or phrases to search
        search_in: Fields to search (title, description, content, comma-separated)
        sources: Comma-separated source IDs (max 20)
        domains: Comma-separated domains to search
        exclude_domains: Domains to exclude
        from_date: Oldest article (ISO 8601 format: YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)
        to_date: Newest article (ISO 8601 format)
        language: Language code (en, es, de, fr, etc.)
        sort_by: Sort order (relevancy, popularity, publishedAt)
        page_size: Results per page (default: 100, max: 100)
        page: Page number
        
    Returns:
        Response dictionary from NewsAPI
    """
    validate_api_key()
    
    params = {
        "apiKey": NEWS_API_KEY,
        "q": query,
        "sortBy": sort_by,
        "pageSize": page_size,
        "page": page,
    }
    
    if search_in:
        params["searchIn"] = search_in
    if sources:
        params["sources"] = ",".join(sources)
    if domains:
        params["domains"] = ",".join(domains)
    if exclude_domains:
        params["excludeDomains"] = ",".join(exclude_domains)
    if from_date:
        params["from"] = from_date
    if to_date:
        params["to"] = to_date
    if language:
        params["language"] = language
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{NEWS_API_BASE_URL}/everything",
            params=params,
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()

