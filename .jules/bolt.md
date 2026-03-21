## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-20 - [API Pagination Early Exit]
**Learning:** When fetching paginated data from an API (e.g., GitHub releases), waiting for an empty page (`if not page_data: break`) always results in an extra, unnecessary API call at the end. If the API returns fewer items than the requested `per_page` size, it guarantees there are no more pages.
**Action:** Implement an early exit condition `if len(page_data) < PER_PAGE: break` to save the overhead of the final redundant API request.
