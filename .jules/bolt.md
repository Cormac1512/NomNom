## 2026-03-18 - [Optimization of fetch_all_releases API calls]
**Learning:** [When fetching pages of data from an API until empty, checking if the current page returned fewer items than the max page size can avoid one whole redundant API request at the end.]
**Action:** [Always look for early break conditions in while loops that fetch paginated APIs. Ensure local artifacts are removed before committing.]
