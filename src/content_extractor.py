import trafilatura
import requests
from PyPDF2 import PdfReader
from io import BytesIO
import logging

logger = logging.getLogger(__name__)

class ContentExtractor:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    def extract_content(self, url):
        """Extract clean text content from a URL (HTML or PDF)."""
        try:
            # Try to fetch the content
            response = self.session.get(url, timeout=10)
            response.raise_for_status()

            content_type = response.headers.get('content-type', '').lower()

            if 'application/pdf' in content_type or url.endswith('.pdf'):
                return self._extract_pdf_content(response.content)
            else:
                return self._extract_html_content(response.text, url)

        except Exception as e:
            logger.error(f"Error extracting content from {url}: {str(e)}")
            return None

    def _extract_html_content(self, html_content, url):
        """Extract clean text from HTML content."""
        try:
            # Use trafilatura to extract clean text
            extracted = trafilatura.extract(
                html_content,
                include_comments=False,
                include_tables=False,
                include_links=False,
                include_images=False,
                include_formatting=False
            )
            return extracted
        except Exception as e:
            logger.error(f"Error extracting HTML content from {url}: {str(e)}")
            return None

    def _extract_pdf_content(self, pdf_content):
        """Extract text from PDF content."""
        try:
            pdf_file = BytesIO(pdf_content)
            pdf_reader = PdfReader(pdf_file)

            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"

            return text.strip()
        except Exception as e:
            logger.error(f"Error extracting PDF content: {str(e)}")
            return None

    def is_blocked(self, url):
        """Check if a website blocks scraping."""
        try:
            response = self.session.get(url, timeout=5)
            # Check for common blocking indicators
            if response.status_code in [403, 429]:
                return True

            # Check for Cloudflare or other protection
            if 'cloudflare' in response.headers.get('server', '').lower():
                return True

            # Check response text for blocking messages
            blocking_keywords = [
                'access denied', 'blocked', 'forbidden', 'captcha',
                'rate limit', 'too many requests', 'bot detected'
            ]

            response_text = response.text.lower()
            for keyword in blocking_keywords:
                if keyword in response_text:
                    return True

            return False
        except Exception as e:
            logger.error(f"Error checking if {url} is blocked: {str(e)}")
            return True
