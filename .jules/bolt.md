## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-24 - [API Pagination Optimization]
**Learning:** When fetching paginated results from the GitHub API, continuing to increment the page until an empty response is received results in one redundant API call. Checking `response.links` for the 'next' relation avoids this overhead.
**Action:** Always check if `"next" in response.links` before incrementing the page variable and making another request in API polling loops.
