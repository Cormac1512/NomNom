## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [API Pagination Optimization]
**Learning:** Naive while-loops for paginating API endpoints result in an extra network request for an empty page after data is exhausted.
**Action:** Use `response.links` to check for a 'next' relation in the headers to break early and prevent the redundant final request.
