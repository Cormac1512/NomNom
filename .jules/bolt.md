## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-26 - [API Polling Optimization]
**Learning:** For Python scripts paginating API endpoints, you can avoid making a redundant extra request that returns an empty page by checking `response.links` for a 'next' relation. This cuts down on unneeded network operations and reduces the risk of hitting rate limits.
**Action:** When working with GitHub's REST API pagination, check if `'next' not in response.links` to exit loops efficiently before pulling the next, empty page.
