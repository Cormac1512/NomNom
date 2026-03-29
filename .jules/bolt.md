## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-02-28 - [API Pagination Skipping Empty Pages]
**Learning:** When using paginated APIs (like GitHub's), making a request that simply returns an empty array to indicate the end of data adds latency and counts towards rate limits, especially when the total item count is an exact multiple of the page size.
**Action:** Always check the `response.links` header for a "next" relation. If it is missing, terminate the loop early rather than fetching the final, guaranteed-empty page.
