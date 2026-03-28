## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-03-28 - Optimize GitHub API Pagination
**Learning:** Fetching data from the GitHub API using incremental page numbers until an empty array is returned results in one redundant, wasteful API request. The `response.links` header accurately indicates if there is a 'next' page.
**Action:** Always check `response.links.get('next', {}).get('url')` when paginating through GitHub API results to prevent unnecessary HTTP requests and avoid hitting rate limits prematurely.
