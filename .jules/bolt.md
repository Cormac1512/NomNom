## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** For Python scripts that paginate API endpoints, depending only on empty responses (e.g. `if not page_data: break`) incurs an unnecessary API request. Checking the `Link` header can prevent fetching the final empty page.
**Action:** Use `if "next" not in response.links: break` to check if there are further pages to fetch, optimizing pagination and avoiding redundant requests.
