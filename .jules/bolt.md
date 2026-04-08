## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-04-08 - [API Pagination Redundancy]
**Learning:** Checking for an empty array to stop pagination requires one unnecessary API request, which increases execution time and API rate limit usage.
**Action:** Use `response.links` to check for the 'next' relation to accurately terminate pagination and avoid redundant requests.
