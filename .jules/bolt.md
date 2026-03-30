## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-18 - [Pagination API Redundancy]
**Learning:** Checking for an empty result set before stopping pagination results in exactly one guaranteed, redundant API request that fetches an empty array.
**Action:** When using `requests` with GitHub API, check `response.links` for the `'next'` key. If missing, break the loop immediately to save an entire HTTP round trip.
