
## 2024-03-16 - GitHub API Requests Overhead
**Learning:** Paginated requests directly using `requests.get()` to the GitHub API within GitHub Actions incur noticeable latency because a new TCP connection is created for each request. For scripts that fetch hundreds of releases, this overhead stacks up.
**Action:** Use `requests.Session()` to enable connection pooling for GitHub API calls within scripts, reusing the underlying TCP connection and drastically speeding up paginated retrievals.
