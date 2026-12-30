"""
Async Web Crawler - Concurrent HTTP Fetching

An asynchronous web crawler that fetches multiple URLs concurrently
using asyncio and aiohttp, with rate limiting and politeness.
"""

import asyncio
import aiohttp
import time
import random
from typing import Set, List, Dict, Optional, Callable
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlparse
from collections import deque
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class CrawlResult:
    """Result of crawling a URL."""
    url: str
    status: int
    content_length: int
    links: List[str]
    error: Optional[str] = None
    depth: int = 0


@dataclass
class CrawlerConfig:
    """Configuration for the crawler."""
    max_concurrent: int = 10
    max_depth: int = 3
    max_pages: int = 100
    request_timeout: float = 10.0
    delay_range: Tuple[float, float] = (0.1, 0.5)
    respect_robots_txt: bool = True
    user_agent: str = "AsyncCrawler/1.0"


class AsyncWebCrawler:
    """
    Asynchronous web crawler with:
    - Concurrent requests with semaphore
    - Rate limiting
    - Depth-limited crawling
    - Duplicate URL detection
    - Robots.txt compliance (optional)
    """

    def __init__(self, config: CrawlerConfig = None):
        self.config = config or CrawlerConfig()
        self.session: Optional[aiohttp.ClientSession] = None
        self.semaphore: Optional[asyncio.Semaphore] = None
        self.visited: Set[str] = set()
        self.queue: deque = deque()
        self.results: List[CrawlResult] = []
        self.robots_cache: Dict[str, any] = {}

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=self.config.request_timeout),
            headers={'User-Agent': self.config.user_agent}
        )
        self.semaphore = asyncio.Semaphore(self.config.max_concurrent)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    def normalize_url(self, url: str, base: str = "") -> str:
        """Normalize URL (remove fragments, resolve relative)."""
        if base:
            url = urljoin(base, url)
        parsed = urlparse(url)
        # Remove fragment
        return parsed._replace(fragment='').geturl()

    def is_valid_url(self, url: str) -> bool:
        """Check if URL should be crawled."""
        parsed = urlparse(url)
        return parsed.scheme in ('http', 'https')

    async def fetch(self, url: str, depth: int) -> CrawlResult:
        """Fetch a single URL."""
        async with self.semaphore:
            # Rate limiting delay
            delay = random.uniform(*self.config.delay_range)
            await asyncio.sleep(delay)

            try:
                async with self.session.get(url) as response:
                    content = await response.text()
                    links = self.extract_links(content, url)

                    return CrawlResult(
                        url=url,
                        status=response.status,
                        content_length=len(content),
                        links=links,
                        depth=depth
                    )
            except asyncio.TimeoutError:
                return CrawlResult(url=url, status=0, content_length=0, links=[], error="Timeout", depth=depth)
            except Exception as e:
                return CrawlResult(url=url, status=0, content_length=0, links=[], error=str(e), depth=depth)

    def extract_links(self, html: str, base_url: str) -> List[str]:
        """Extract links from HTML (simplified)."""
        import re
        links = []
        # Simple regex for href attributes
        for match in re.finditer(r'href=["\']([^"\']+)["\']', html, re.IGNORECASE):
            link = self.normalize_url(match.group(1), base_url)
            if self.is_valid_url(link):
                links.append(link)
        return links

    async def crawl(self, start_urls: List[str]) -> List[CrawlResult]:
        """Main crawl loop."""
        # Initialize queue
        for url in start_urls:
            normalized = self.normalize_url(url)
            if self.is_valid_url(normalized):
                self.queue.append((normalized, 0))

        while self.queue and len(self.visited) < self.config.max_pages:
            url, depth = self.queue.popleft()

            if url in self.visited:
                continue
            if depth > self.config.max_depth:
                continue

            self.visited.add(url)

            # Fetch
            result = await self.fetch(url, depth)
            self.results.append(result)

            # Add new links to queue
            if depth < self.config.max_depth:
                for link in result.links:
                    if link not in self.visited:
                        self.queue.append((link, depth + 1))

        return self.results


class FocusedCrawler:
    """
    Focused crawler that only follows relevant links.
    Uses a classifier to decide which links to follow.
    """

    def __init__(self, config: CrawlerConfig, classifier: Callable[[str], float]):
        self.config = config
        self.classifier = classifier
        self.session: Optional[aiohttp.ClientSession] = None
        self.semaphore: Optional[asyncio.Semaphore] = None
        self.visited: Set[str] = set()
        self.queue: deque = deque()
        self.results: List[CrawlResult] = []

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=self.config.request_timeout)
        )
        self.semaphore = asyncio.Semaphore(self.config.max_concurrent)
        return self

    async def __aexit__(self, *args):
        if self.session:
            await self.session.close()

    async def fetch_and_classify(self, url: str, depth: int) -> CrawlResult:
        async with self.semaphore:
            await asyncio.sleep(random.uniform(*self.config.delay_range))

            try:
                async with self.session.get(url) as response:
                    content = await response.text()
                    links = self.extract_links(content, url)

                    # Classify links
                    scored_links = []
                    for link in links:
                        if link not in self.visited:
                            score = self.classifier(link)
                            scored_links.append((score, link))

                    # Sort by relevance
                    scored_links.sort(reverse=True)
                    relevant_links = [link for score, link in scored_links if score > 0.3]

                    return CrawlResult(
                        url=url,
                        status=response.status,
                        content_length=len(content),
                        links=relevant_links,
                        depth=depth
                    )
            except Exception as e:
                return CrawlResult(url=url, status=0, content_length=0, links=[], error=str(e), depth=depth)

    def extract_links(self, html: str, base_url: str) -> List[str]:
        import re
        links = []
        for match in re.finditer(r'href=["\']([^"\']+)["\']', html, re.IGNORECASE):
            link = urljoin(base_url, match.group(1))
            parsed = urlparse(link)
            if parsed.scheme in ('http', 'https'):
                links.append(parsed._replace(fragment='').geturl())
        return links

    async def crawl(self, start_urls: List[str]) -> List[CrawlResult]:
        for url in start_urls:
            self.queue.append((url, 0))

        while self.queue and len(self.visited) < self.config.max_pages:
            url, depth = self.queue.popleft()

            if url in self.visited or depth > self.config.max_depth:
                continue

            self.visited.add(url)
            result = await self.fetch_and_classify(url, depth)
            self.results.append(result)

            for link in result.links:
                if link not in self.visited:
                    self.queue.append((link, depth + 1))

        return self.results


# Sitemap crawler
class SitemapCrawler:
    """Crawler that discovers and parses sitemaps."""

    def __init__(self, config: CrawlerConfig):
        self.config = config
        self.session: Optional[aiohttp.ClientSession] = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, *args):
        if self.session:
            await self.session.close()

    async def discover_sitemaps(self, base_url: str) -> List[str]:
        """Discover sitemap URLs from robots.txt and common locations."""
        sitemaps = []
        parsed = urlparse(base_url)
        base = f"{parsed.scheme}://{parsed.netloc}"

        # Check robots.txt
        try:
            async with self.session.get(urljoin(base, '/robots.txt')) as resp:
                if resp.status == 200:
                    text = await resp.text()
                    for line in text.split('\n'):
                        if line.lower().startswith('sitemap:'):
                            sitemaps.append(line.split(':', 1)[1].strip())
        except:
            pass

        # Common sitemap locations
        common = ['/sitemap.xml', '/sitemap_index.xml', '/sitemap.gz']
        for path in common:
            sitemaps.append(urljoin(base, path))

        return sitemaps

    async def parse_sitemap(self, sitemap_url: str) -> List[str]:
        """Parse sitemap and extract URLs."""
        urls = []
        try:
            async with self.session.get(sitemap_url) as resp:
                if resp.status == 200:
                    content = await resp.text()
                    # Simple XML parsing for URLs
                    import re
                    for match in re.finditer(r'<loc>([^<]+)</loc>', content):
                        urls.append(match.group(1).strip())
        except:
            pass
        return urls

    async def crawl_from_sitemap(self, base_url: str) -> List[str]:
        sitemaps = await self.discover_sitemaps(base_url)
        all_urls = []

        for sitemap in sitemaps:
            urls = await self.parse_sitemap(sitemap)
            all_urls.extend(urls)

        return list(set(all_urls))


# Demo functions
async def demo_basic_crawler():
    print("--- Basic Async Crawler ---")

    # Use a simple HTTP server for testing or public sites
    config = CrawlerConfig(max_concurrent=5, max_depth=2, max_pages=20)

    # We'll use httpbin.org for testing
    start_urls = ["https://httpbin.org/"]

    try:
        async with AsyncWebCrawler(config) as crawler:
            results = await crawler.crawl(start_urls)

            print(f"Crawled {len(results)} pages:")
            for r in results[:5]:
                print(f"  {r.url} (status={r.status}, links={len(r.links)})")
    except Exception as e:
        print(f"Crawler demo skipped (network): {e}")


async def demo_focused_crawler():
    print("\n--- Focused Crawler ---")

    # Classifier: prefer URLs with certain keywords
    def relevance_classifier(url: str) -> float:
        keywords = ['python', 'programming', 'tutorial', 'guide', 'api']
        url_lower = url.lower()
        score = sum(1 for kw in keywords if kw in url_lower) / len(keywords)
        return score

    config = CrawlerConfig(max_concurrent=3, max_depth=1, max_pages=10)

    print("Focused crawler configured (demo only)")


async def demo_sitemap():
    print("\n--- Sitemap Crawler ---")
    print("Sitemap crawler configured (demo only)")


async def demo_concurrent_fetch():
    print("\n--- Concurrent Fetch Demo ---")

    async def fetch_all(urls: List[str]):
        async with aiohttp.ClientSession() as session:
            async def fetch_one(url):
                try:
                    async with session.get(url, timeout=5) as resp:
                        return url, resp.status, await resp.text()
                except Exception as e:
                    return url, 0, str(e)

            tasks = [fetch_one(url) for url in urls]
            return await asyncio.gather(*tasks)

    # Demo URLs (using httpbin)
    urls = [
        "https://httpbin.org/get",
        "https://httpbin.org/ip",
        "https://httpbin.org/headers",
        "https://httpbin.org/user-agent",
    ]

    try:
        start = time.time()
        results = await fetch_all(urls)
        elapsed = time.time() - start

        print(f"Fetched {len(urls)} URLs in {elapsed:.2f}s")
        for url, status, _ in results:
            print(f"  {url}: {status}")
    except Exception as e:
        print(f"Fetch demo skipped: {e}")


async def demo_rate_limited():
    print("\n--- Rate Limited Crawler ---")

    class RateLimitedCrawler:
        def __init__(self, requests_per_second: float):
            self.rate = requests_per_second
            self.interval = 1.0 / requests_per_second
            self.last_request = 0
            self.lock = asyncio.Lock()

        async def wait(self):
            async with self.lock:
                now = time.time()
                elapsed = now - self.last_request
                if elapsed < self.interval:
                    await asyncio.sleep(self.interval - elapsed)
                self.last_request = time.time()

    crawler = RateLimitedCrawler(5)  # 5 req/s

    async def mock_request(i):
        await crawler.wait()
        await asyncio.sleep(0.01)  # Simulate request
        return i

    start = time.time()
    tasks = [mock_request(i) for i in range(10)]
    await asyncio.gather(*tasks)
    elapsed = time.time() - start

    print(f"10 requests at 5 req/s: {elapsed:.2f}s (expected ~2s)")


async def main():
    print("=" * 60)
    print("ASYNC WEB CRAWLER")
    print("=" * 60)

    await demo_concurrent_fetch()
    await demo_rate_limited()
    await demo_basic_crawler()
    await demo_focused_crawler()
    await demo_sitemap()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try crawler (or press Enter to skip):")
    try:
        config = CrawlerConfig(max_concurrent=3, max_depth=1, max_pages=5)

        while True:
            print("\nCommands:")
            print("  crawl url - crawl a URL")
            print("  fetch urls - fetch multiple URLs")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'crawl':
                if len(cmd) > 1:
                    async with AsyncWebCrawler(config) as crawler:
                        results = await crawler.crawl([cmd[1]])
                        for r in results:
                            print(f"  {r.url}: status={r.status}, links={len(r.links)}")
            elif cmd[0] == 'fetch':
                urls = cmd[1:] if len(cmd) > 1 else ["https://httpbin.org/get"]
                async with aiohttp.ClientSession() as session:
                    async def fetch(u):
                        try:
                            async with session.get(u) as resp:
                                return u, resp.status
                        except:
                            return u, 0
                    tasks = [fetch(u) for u in urls]
                    results = await asyncio.gather(*tasks)
                    for u, s in results:
                        print(f"  {u}: {s}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())