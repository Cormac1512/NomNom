## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-25 - [GitHub API Pagination Optimization]
**Learning:** Checking for an empty page at the end of pagination incurs an extra redundant HTTP request. When combined with rate limiting and network latency, this adds up unnecessarily.
**Action:** Check `response.links` for the 'next' relation to determine if another page exists, bypassing the final redundant request and saving execution time.
