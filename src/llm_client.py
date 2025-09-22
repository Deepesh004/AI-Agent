import os
import openai
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class LLMClient:
    def __init__(self, api_key: str):
        openai.api_key = api_key

    def summarize_content(self, content: str, query: str, max_length: int = 1000) -> str:
        """Summarize the extracted content using OpenAI."""
        try:
            prompt = f"""
Based on the following content, provide a comprehensive summary of the key information related to: "{query}"

Content:
{content}

Please provide a clear, well-structured summary that captures the main points and insights. Keep the summary under {max_length} characters.
"""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful research assistant that provides clear, concise summaries of web content."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=min(500, max_length // 4),  # Rough token estimation
                temperature=0.3
            )

            summary = response.choices[0].message.content.strip()
            return summary

        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return f"Error generating summary: {str(e)}"

    def extract_key_points(self, content: str, query: str) -> List[str]:
        """Extract key points from the content."""
        try:
            prompt = f"""
Extract the 5-7 most important key points from the following content related to: "{query}"

Content:
{content}

Format each key point as a bullet point starting with "- ".
"""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that extracts key points from content."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.2
            )

            key_points_text = response.choices[0].message.content.strip()
            key_points = [line.strip()[2:] if line.strip().startswith('- ') else line.strip()
                         for line in key_points_text.split('\n') if line.strip()]

            return key_points

        except Exception as e:
            logger.error(f"Error extracting key points: {str(e)}")
            return [f"Error extracting key points: {str(e)}"]
