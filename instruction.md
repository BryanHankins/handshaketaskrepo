Analyze the Apache-style access log at /app/access.log and write a JSON summary to /app/report.json.

The report must contain exactly these fields:
1. "total_requests": integer count of all log lines
2. "unique_ips": integer count of distinct client IPs
3. "top_path": string, the most-requested request path