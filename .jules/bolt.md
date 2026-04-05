## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Redundant API Polling Optimization]
**Learning:** In API polling scripts, checking for an empty `page_data` response requires making a complete, unnecessary HTTP request just to discover pagination has ended. For APIs like GitHub's that return `Link` headers, you can check `response.links` for a 'next' relation to determine immediately if another page exists.
**Action:** When paginating through APIs that support Link headers, always check if `"next" in response.links` before making the next request to prevent an empty, redundant fetch, reducing API rate limit usage and total execution time.
