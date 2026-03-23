## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-23 - GitHub API Pagination Optimization
**Learning:** Using `response.links.get("next")` is a more efficient way to handle GitHub API pagination in Python scripts compared to auto-incrementing a page counter. It prevents an extra HTTP request that just returns an empty dataset when the last valid page is reached.
**Action:** When interacting with the GitHub API, check the 'next' relation in the response headers to optimize pagination and avoid redundant requests for empty pages.
