## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [Avoid Redundant API Pagination]
**Learning:** When paginating API requests, fetching until an empty page is returned results in one completely wasted request.
**Action:** Always check `response.links` for the 'next' relation to determine if another page needs to be fetched, avoiding a redundant API call at the end of the results.
