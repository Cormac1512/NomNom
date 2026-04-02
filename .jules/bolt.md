## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-04-02 - Eliminate Redundant Empty-Page GitHub API Requests
**Learning:** In GitHub Action scripts using the GitHub API (like `generate_badges_downloads.py`), fetching pagination until an empty list `[]` is returned results in a redundant final request. For repositories nearing the rate limits or running frequently, this is wasteful.
**Action:** Use `response.links.get("next")` to detect the next page instead of blindly iterating and checking for empty pages, avoiding the final redundant HTTP request. Also, `requests` can cleanly construct query strings using the `params` argument, helping keep lines under the 79-character limit for `flake8`.
