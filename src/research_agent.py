import logging
import time
from typing import Dict, List, Optional
from .web_search import WebSearch
from .content_extractor import ContentExtractor
from .llm_client import LLMClient
from .database import Database

logger = logging.getLogger(__name__)

class ResearchAgent:
    def __init__(self, tavily_api_key: str, openai_api_key: str, db_path: str):
        self.web_search = WebSearch(tavily_api_key)
        self.content_extractor = ContentExtractor()
        self.llm_client = LLMClient(openai_api_key)
        self.database = Database(db_path)

    def research_query(self, query: str, max_sources: int = 3) -> Dict:
        """Perform research on a query and return structured results."""
        start_time = time.time()

        try:
            logger.info(f"Starting research for query: {query}")

            # Step 1: Search for sources
            search_results = self.web_search.search(query, max_results=max_sources * 2)

            if not search_results:
                return {
                    'success': False,
                    'error': 'No search results found',
                    'query': query
                }

            # Step 2: Extract content from sources
            sources = []
            for result in search_results[:max_sources]:
                url = result['url']
                title = result['title']

                logger.info(f"Processing source: {title} ({url})")

                # Check if blocked
                if self.content_extractor.is_blocked(url):
                    logger.warning(f"Source blocked: {url}")
                    sources.append({
                        'title': title,
                        'url': url,
                        'content': 'Content extraction blocked by website',
                        'blocked': True
                    })
                    continue

                # Extract content
                content = self.content_extractor.extract_content(url)

                if content:
                    sources.append({
                        'title': title,
                        'url': url,
                        'content': content,
                        'blocked': False
                    })
                else:
                    sources.append({
                        'title': title,
                        'url': url,
                        'content': 'Failed to extract content',
                        'blocked': False
                    })

            if not sources:
                return {
                    'success': False,
                    'error': 'No content could be extracted from sources',
                    'query': query
                }

            # Step 3: Combine content for summarization
            combined_content = "\n\n".join([
                f"Source: {source['title']}\n{source['content']}"
                for source in sources if not source['blocked']
            ])

            # Step 4: Generate summary
            summary = self.llm_client.summarize_content(combined_content, query)

            # Step 5: Extract key points
            key_points = self.llm_client.extract_key_points(combined_content, query)

            # Step 6: Prepare result
            result = {
                'success': True,
                'query': query,
                'sources': sources,
                'summary': summary,
                'key_points': key_points,
                'processing_time': time.time() - start_time
            }

            # Step 7: Save to database
            try:
                report_id = self.database.save_report(
                    query=query,
                    sources=sources,
                    summary=summary,
                    key_points=key_points
                )
                result['report_id'] = report_id
                logger.info(f"Report saved with ID: {report_id}")
            except Exception as e:
                logger.error(f"Failed to save report to database: {str(e)}")
                result['database_error'] = str(e)

            return result

        except Exception as e:
            logger.error(f"Research failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'query': query,
                'processing_time': time.time() - start_time
            }
