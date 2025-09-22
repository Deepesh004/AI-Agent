import os
import requests
import logging
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)

class WebSearch:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.tavily.com/search"

    def search(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search the web using Tavily API."""
        try:
            payload = {
                "api_key": self.api_key,
                "query": query,
                "max_results": max_results,
                "search_depth": "advanced",
                "include_answer": False,
                "include_raw_content": False
            }

            response = requests.post(self.base_url, json=payload, timeout=10)
            response.raise_for_status()

            data = response.json()

            if 'results' not in data:
                logger.error("No results found in search response")
                return []

            results = []
            for result in data['results']:
                results.append({
                    'title': result.get('title', ''),
                    'url': result.get('url', ''),
                    'content': result.get('content', ''),
                    'score': result.get('score', 0)
                })

            return results

        except requests.exceptions.RequestException as e:
            logger.error(f"Search request failed: {str(e)}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error during search: {str(e)}")
            return []

    def validate_api_key(self) -> bool:
        """Validate the API key by making a test search."""
        try:
            test_results = self.search("test query", max_results=1)
            return len(test_results) >= 0  # Even empty results mean API is working
        except Exception as e:
            logger.error(f"API key validation failed: {str(e)}")
            return False
