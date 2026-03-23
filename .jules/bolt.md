## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [GitHub API Pagination Optimization]
**Learning:** When interacting with the GitHub API in Python scripts, relying on an empty array to break out of pagination loops results in a redundant API request (and potential rate-limit hit) for the final empty page. The API includes Link headers detailing pagination.
**Action:** Use `response.links` and check for the 'next' relation to break the loop efficiently, avoiding the redundant request.
