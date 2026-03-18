## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-15 - [Redundant API Pagination Request Optimization]
**Learning:** Pagination logic that only breaks when `page_data` is empty will make a guaranteed unnecessary API call whenever `total_items % items_per_page != 0`. For small sets (e.g., `< items_per_page`), this doubles the number of API calls.
**Action:** Add a check to break early if `len(page_data) < items_per_page` to prevent the unnecessary subsequent call that will definitely return empty.
