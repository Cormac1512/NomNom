## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Redundant API Pagination Request Optimization]
**Learning:** Blindly fetching API pages until getting an empty response wastes one API call. For scripts that run frequently or deal with rate limits, this adds unnecessary execution overhead.
**Action:** Use `response.links` to check for the `'next'` relation to immediately break out of the pagination loop after fetching the final page.
