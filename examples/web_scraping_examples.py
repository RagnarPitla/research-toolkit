"""
Web Scraping Examples
=====================
Various methods for scraping websites and extracting content.
"""

import requests
from bs4 import BeautifulSoup
import httpx
import asyncio

# =============================================================================
# 1. Basic Web Scraping with Requests + BeautifulSoup
# =============================================================================

def scrape_with_requests(url: str) -> dict:
    """Simple web scraping with requests and BeautifulSoup."""
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
    })
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'lxml')
    
    return {
        'title': soup.title.string if soup.title else None,
        'headings': [h.text.strip() for h in soup.find_all(['h1', 'h2', 'h3'])],
        'paragraphs': [p.text.strip() for p in soup.find_all('p')[:5]],
        'links': [a.get('href') for a in soup.find_all('a', href=True)[:10]]
    }


# =============================================================================
# 2. Async Web Scraping with httpx
# =============================================================================

async def scrape_multiple_urls(urls: list[str]) -> list[dict]:
    """Scrape multiple URLs concurrently."""
    async with httpx.AsyncClient() as client:
        tasks = [client.get(url) for url in urls]
        responses = await asyncio.gather(*tasks, return_exceptions=True)
        
    results = []
    for url, response in zip(urls, responses):
        if isinstance(response, Exception):
            results.append({'url': url, 'error': str(response)})
        else:
            soup = BeautifulSoup(response.text, 'lxml')
            results.append({
                'url': url,
                'title': soup.title.string if soup.title else None
            })
    return results


# =============================================================================
# 3. Browser Automation with Playwright
# =============================================================================

async def scrape_with_playwright(url: str) -> dict:
    """Scrape JavaScript-rendered content with Playwright."""
    from playwright.async_api import async_playwright
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url)
        
        # Wait for content to load
        await page.wait_for_load_state('networkidle')
        
        # Extract content
        title = await page.title()
        content = await page.content()
        
        # Take screenshot
        await page.screenshot(path='screenshot.png')
        
        await browser.close()
        
    soup = BeautifulSoup(content, 'lxml')
    return {
        'title': title,
        'text_content': soup.get_text()[:1000]
    }


# =============================================================================
# 4. Article Extraction with Trafilatura
# =============================================================================

def extract_article(url: str) -> dict:
    """Extract clean article text from a URL."""
    import trafilatura
    
    downloaded = trafilatura.fetch_url(url)
    text = trafilatura.extract(downloaded, include_comments=False)
    metadata = trafilatura.extract_metadata(downloaded)
    
    return {
        'text': text,
        'title': metadata.title if metadata else None,
        'author': metadata.author if metadata else None,
        'date': metadata.date if metadata else None
    }


# =============================================================================
# 5. News Article Extraction with newspaper3k
# =============================================================================

def extract_news_article(url: str) -> dict:
    """Extract news article with newspaper3k."""
    from newspaper import Article
    
    article = Article(url)
    article.download()
    article.parse()
    article.nlp()  # Natural language processing
    
    return {
        'title': article.title,
        'authors': article.authors,
        'publish_date': article.publish_date,
        'text': article.text,
        'summary': article.summary,
        'keywords': article.keywords,
        'top_image': article.top_image
    }


# =============================================================================
# 6. REST API Requests
# =============================================================================

def fetch_api_data(api_url: str, params: dict = None) -> dict:
    """Fetch data from a REST API."""
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    return response.json()


def post_api_data(api_url: str, data: dict) -> dict:
    """Post data to a REST API."""
    response = requests.post(api_url, json=data)
    response.raise_for_status()
    return response.json()


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Basic scraping
    result = scrape_with_requests("https://example.com")
    print("Basic scraping result:", result)
    
    # Example: Async scraping
    # urls = ["https://example.com", "https://httpbin.org/get"]
    # results = asyncio.run(scrape_multiple_urls(urls))
    # print(results)
    
    # Example: Playwright (for JS-rendered pages)
    # result = asyncio.run(scrape_with_playwright("https://example.com"))
    # print(result)
    
    print("\n✅ Web scraping tools ready!")
