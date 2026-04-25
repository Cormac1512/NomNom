## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-15 - [API Polling Link Optimization]
**Learning:** For Python scripts that paginate GitHub API endpoints, checking for the existence of a 'next' relation in `response.links` avoids making a redundant network request for the final empty page.
**Action:** Always check `response.links` when paginating to save one extra HTTP call at the end of the collection.
