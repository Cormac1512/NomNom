## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-03-31 - [GitHub API Pagination Optimization]
**Learning:** When fetching paginated results from the GitHub API using `requests.Session()`, making subsequent requests when `response.links` does not contain a 'next' relation results in a redundant, unneeded API call for an empty array (which is how GitHub handles out-of-bounds pages). Since we make 1 requests total, reducing requests is a measurable optimization.
**Action:** Always check `if "next" not in response.links` to exit pagination loops early before querying the next empty page, avoiding unnecessary network latency and rate-limiting.
