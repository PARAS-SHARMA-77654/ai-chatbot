"""
NovaMind Web Search Module
==========================
Handles web searching using DuckDuckGo and page content extraction.
"""

from duckduckgo_search import DDGS
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

class WebSearch:
    """Handles web search operations"""
    
    def __init__(self):
        self.ddgs = DDGS()
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
    
    def search(self, query: str, max_results: int = 3) -> str:
        """
        Search for a query and return a summarized context.
        """
        try:
            results = list(self.ddgs.text(query, max_results=max_results))
            if not results:
                return "No results found."
            
            context = f"Web Search Results for '{query}':\n\n"
            
            for i, r in enumerate(results, 1):
                title = r.get('title', 'No Title')
                link = r.get('href', '#')
                snippet = r.get('body', 'No description available.')
                
                context += f"Source {i}: {title}\n"
                context += f"URL: {link}\n"
                context += f"Summary: {snippet}\n\n"
            
            return context
            
        except Exception as e:
            return f"Search error: {str(e)}"
    
    def get_content(self, url: str) -> str:
        """Fetch and extract text content from a URL"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.extract()
            
            text = soup.get_text()
            
            # Break into lines and remove leading/trailing space on each
            lines = (line.strip() for line in text.splitlines())
            # Break multi-headlines into a line each
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            # Drop blank lines
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            return text[:2000] + "..." if len(text) > 2000 else text
            
        except Exception as e:
            return f"Error fetching content: {str(e)}"

# Global instance
web_search = WebSearch()

def get_web_search() -> WebSearch:
    return web_search
