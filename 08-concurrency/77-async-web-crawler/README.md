# Program 77: Async Web Crawler

## Problem
Build an asynchronous web crawler for concurrent HTTP fetching.

## Approach
**Async Crawler** using asyncio + aiohttp:
- Semaphore for concurrency control
- Rate limiting with delays
- Depth-limited BFS crawling
- Duplicate detection with visited set
- Robots.txt compliance

## Components
1. Basic crawler
2. Focused crawler (with classifier)
3. Sitemap crawler
4. Rate limiter

## How to Run
```bash
python 08-concurrency/77-async-web-crawler/main.py
```

## Sample Output
```
=== ASYNC WEB CRAWLER ===

--- Concurrent Fetch Demo ---
Fetched 4 URLs in 0.45s
  https://httpbin.org/get: 200
  https://httpbin.org/ip: 200
```

## Try It Yourself
1. Add distributed crawling with Redis
2. Implement incremental crawling
3. Add content extraction (BeautifulSoup)
4. Create crawler with proxy rotation