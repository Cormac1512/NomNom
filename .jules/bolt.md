## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** When paginating GitHub API with requests, blindly fetching pages until an empty list is returned results in a redundant API request.
**Action:** Check the "next" relation in response.links to stop pagination immediately when the last page is reached, saving an unnecessary API call.
