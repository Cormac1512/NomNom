## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-20 - [GitHub API Pagination Optimization]
**Learning:** When fetching paginated data from the GitHub API with a specified `per_page` size, receiving fewer items than the requested size indicates the last page has been reached. An additional request to fetch the next page (which will return empty) is unnecessary and adds overhead.
**Action:** Always check `len(page_data) < PER_PAGE` in the pagination loop to break early and prevent unnecessary, empty API requests.
