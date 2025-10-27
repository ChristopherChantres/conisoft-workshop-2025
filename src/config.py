"""
Configuration and validation for NewsAPI.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# Configuration
NEWS_API_BASE_URL = "https://newsapi.org/v2"
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def validate_api_key() -> None:
    """Validate that API key is set."""
    if not NEWS_API_KEY:
        raise ValueError(
            "NEWS_API_KEY environment variable is not set. "
            "Please set it before running the server."
        )

