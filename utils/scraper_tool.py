from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from playwright.sync_api import sync_playwright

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
    """Scrapes the text content of a given website URL using a real browser to bypass bot protections."""
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=15000)
            page.wait_for_timeout(3000) 
            text = page.evaluate("document.body.innerText")
            browser.close()
            return text[:5000] 
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"
