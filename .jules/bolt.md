## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Optimize GitHub API Pagination]
**Learning:** When paginating GitHub API with requests, fetching until an empty page is returned results in one redundant HTTP request. Checking response.links for the 'next' relation avoids this extra network call.
**Action:** Use 'next' in response.links to terminate pagination loops instead of relying on empty page data.
