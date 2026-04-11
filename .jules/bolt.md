## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Optimize API Pagination by checking links]
**Learning:** GitHub API responses include a 'links' dictionary that can be checked for the 'next' relation to determine if another page exists, avoiding a redundant request that returns an empty list.
**Action:** Always check 'next' in response.links before making the next pagination request.
