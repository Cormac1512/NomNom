## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [GitHub API Pagination Optimization]
**Learning:** Polling GitHub API pages until an empty array is returned incurs a 100% redundant HTTP request at the end of the collection sequence.
**Action:** Rely on the `Link` header (`response.links` in `requests`) to determine if a `next` page exists, completely bypassing the final redundant request and saving execution time.
