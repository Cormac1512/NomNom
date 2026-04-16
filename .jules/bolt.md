## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [API Pagination Optimization]
**Learning:** When fetching paginated data from GitHub's API, looping until an empty page is returned incurs a 100% redundant API request.
**Action:** Check `response.links` for the 'next' relation to break the loop early, saving an entire network round-trip and reducing rate-limit consumption.
