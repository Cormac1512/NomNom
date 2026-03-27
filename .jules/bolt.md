## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-15 - [API Polling Optimization]
**Learning:** Checking `response.links` for the 'next' relation avoids making redundant API calls for empty pages at the end of pagination.
**Action:** Always verify `response.links` for pagination continuation before issuing further requests to avoid empty responses.
