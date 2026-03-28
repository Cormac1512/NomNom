## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-15 - [API Polling Redundancy Prevention]
**Learning:** Checking `response.links` for the 'next' relation when paginating through GitHub APIs eliminates an entire redundant network request for an empty final page, conserving execution time and rate limits.
**Action:** Always check HTTP response Link headers or `response.links` for pagination continuation rather than relying solely on returning an empty payload.
