## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-24 - [Avoid Redundant API Pagination Requests]
**Learning:** Checking for an empty response on paginated API endpoints causes one unnecessary network request at the end of the data stream. GitHub's API provides a `Link` header with a `"next"` relation to indicate if more pages exist.
**Action:** Always check `response.links` for the `"next"` relation (e.g., `if "next" not in response.links: break`) to terminate the pagination loop early and save a round-trip network call.
