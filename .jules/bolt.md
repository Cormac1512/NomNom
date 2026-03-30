## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-02-12 - [GitHub API Pagination Overhead]
**Learning:** When interacting with the GitHub API in Python scripts using `requests`, naively looping until an empty page is returned incurs an unnecessary API request overhead, wasting time and rate limit quotas.
**Action:** Always check `response.links` for the 'next' relation to optimize pagination and avoid redundant requests for empty pages.