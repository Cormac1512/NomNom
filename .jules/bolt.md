## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Pagination Optimization]
**Learning:** Checking the data array length or doing a check for empty items in a pagination loop makes one extra redundant request after all elements have been fetched.
**Action:** Use `response.links` (or `next` in it) to check if another page is available.
