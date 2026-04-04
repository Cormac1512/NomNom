## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** Blindly incrementing the page counter until an empty array is returned results in one redundant HTTP request. When using GitHub's REST API, the `response.links` dictionary reliably indicates if there are more pages.
**Action:** Use `if "next" in response.links:` to preemptively stop looping, eliminating the latency of fetching the empty final page. Also use `params={"per_page": PER_PAGE}` rather than inline f-strings to keep lines under 79 characters.
