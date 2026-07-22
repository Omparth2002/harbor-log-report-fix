Analyze the Apache-style access log located at /app/access.log.

Generate a JSON report and save it to:

/app/report.json

Success criteria:

1. The output must be valid JSON.
2. total_requests equals the total number of log entries.
3. unique_ips equals the number of distinct client IP addresses.
4. top_path equals the most frequently requested request path.