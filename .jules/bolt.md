## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-09 - [GitHub API Pagination Optimization]
**Learning:** Checking for an empty page to terminate pagination results in one redundant API call. The GitHub API provides Link headers indicating whether a 'next' page exists.
**Action:** Inspect `response.links.get('next')` to stop pagination immediately after the final populated page, reducing total API requests by 1.
