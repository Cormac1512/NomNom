## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-10-24 - [API Pagination Optimization]
**Learning:** When paginating REST API endpoints using a `per_page` query parameter, requesting pages until an empty list is returned results in one unnecessary final request.
**Action:** Check if the length of the current page's results is less than `per_page`. If so, it is guaranteed to be the last page, allowing an early loop break and saving a full HTTP request lifecycle.
