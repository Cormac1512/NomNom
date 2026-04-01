## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Extraneous Requests]
**Learning:** Naively iterating until an empty page is returned during GitHub API pagination causes an unnecessary API request which eats into the strict 60 requests/hour unauthenticated rate limit.
**Action:** Check the `response.links` header for a 'next' relation to break early and prevent making a redundant request when the final populated page is reached.
