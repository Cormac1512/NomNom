## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-04-02 - Optimize GitHub API Pagination in Python scripts
**Learning:** In Python scripts using `requests` for GitHub API pagination, fetching pages blindly until an empty result returns an unnecessary 404/empty page. Additionally, not utilizing the `params` kwarg leads to messy string formatting and `flake8` line length violations.
**Action:** Always check `if "next" not in response.links` to exit the loop early without firing the redundant request. Always pass URL queries cleanly via the `params` dictionary to ensure we stay under the 79-character strict line limit.
