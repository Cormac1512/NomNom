## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-20 - [API Pagination Optimization]
**Learning:** When paginating GitHub API endpoints in Python scripts, checking `response.links` for the 'next' relation avoids making a redundant API request when retrieving the final page.
**Action:** Always check `response.links` when paginating to save an extra request per run, optimizing execution time and API rate limits.
