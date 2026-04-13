## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** Checking the HTTP Link header (via `response.links.get('next')`) to determine if there are more pages avoids making a redundant API request when the last page returns exactly `PER_PAGE` items.
**Action:** Always check the `Link` header for pagination next pages rather than relying on empty responses, avoiding unnecessary network requests.
