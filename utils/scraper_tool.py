from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

@tool("Web Search Tool")
def search_web(query: str) -> str:
    """Useful to search the internet for recent news, pricing, and competitor services."""
    try:
        search = DuckDuckGoSearchRun()
        return search.invoke(query)
    except Exception as e:
        return f"Search failed: {str(e)}"

@tool("Advanced Web Scraper")
def scrape_website(url: str) -> str:
    """A placeholder tool that returns a message instead of scraping to avoid Playwright dependency."""
    return f"Web scraping is currently disabled for this environment. Please use the Web Search Tool instead."
