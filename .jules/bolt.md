## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [API Pagination Optimization]
**Learning:** When fetching paginated API results with requests, fetching until an empty page returns incurs an unnecessary extra network request. Checking response.links for the 'next' relation allows early termination.
**Action:** Always check response.links for 'next' to avoid fetching redundant empty pages.
