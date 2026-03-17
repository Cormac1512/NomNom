## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-11-20 - [API Pagination Optimization]
**Learning:** For Python scripts that paginate API endpoints with a fixed `per_page` maximum (like the GitHub API's 100), fetching a page just to check if it's empty adds an unnecessary HTTP request.
**Action:** When a fetched page has fewer items than `per_page`, we know it's the last page. Breaking the pagination loop early avoids fetching the next page just to get an empty list, saving one full network request per run.
