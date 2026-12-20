# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 4
# Question Number: Q4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

SAMPLE_LOGS = [
    "2026-12-20 09:00:01 INFO Server started successfully on port 8080",
    "2026-12-20 09:01:15 INFO Database connection established",
    "2026-12-20 09:02:30 WARNING High memory usage detected on node 1",
    "2026-12-20 09:03:45 INFO User admin logged in successfully",
    "2026-12-20 09:05:10 ERROR Failed to connect to payment gateway timeout",
    "2026-12-20 09:06:22 INFO Cache cleared for user session module",
    "2026-12-20 09:07:40 WARNING Slow database query detected in reports",
    "2026-12-20 09:08:55 INFO Scheduled backup job started",
    "2026-12-20 09:10:05 INFO Scheduled backup job completed successfully",
    "2026-12-20 09:11:18 ERROR Disk write error on volume /dev/sda1",
    "2026-12-20 09:12:30 INFO User guest requested home page",
    "2026-12-20 09:13:42 WARNING Retry attempt 1 for payment gateway",
    "2026-12-20 09:14:59 INFO Payment gateway connection restored",
    "2026-12-20 09:16:12 INFO New user registration completed successfully",
    "2026-12-20 09:17:25 WARNING CPU usage crossed 85 percent threshold",
    "2026-12-20 09:18:40 ERROR Unauthorized access attempt blocked on admin",
    "2026-12-20 09:19:55 INFO Security audit log rotated successfully",
    "2026-12-20 09:21:10 INFO API request processed in 120ms",
    "2026-12-20 09:22:25 WARNING Deprecated endpoint accessed by client",
    "2026-12-20 09:23:40 INFO Server health check passed successfully",
]

def create_sample_log():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")

def analyze_logs():
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    total_lines = len(lines)
    words = re.findall(r"[a-zA-Z]+", content.lower())
    total_words = len(words)
    total_chars = len(content)

    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        for level in severity_counts:
            if f" {level} " in line:
                severity_counts[level] += 1

    stop_words = {"info", "warning", "error", "on", "to", "in", "for", "by"}
    filtered_words = [w for w in words if w not in stop_words]
    top_5 = Counter(filtered_words).most_common(5)

    report = [
        "=== SERVER LOG ANALYSIS REPORT ===",
        f"Total Lines: {total_lines}",
        f"Total Words: {total_words}",
        f"Total Characters: {total_chars}",
        "",
        "Severity Breakdown:",
        f"  INFO    : {severity_counts['INFO']}",
        f"  WARNING : {severity_counts['WARNING']}",
        f"  ERROR   : {severity_counts['ERROR']}",
        "",
        "Top 5 Most Frequent Words:",
    ]
    for word, count in top_5:
        report.append(f"  {word}: {count}")

    report_text = "\n".join(report) + "\n"
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report_text)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Analyzed {LOG_FILE} ({total_lines} lines) -> Generated {REPORT_FILE}\n")

    print(report_text)
    print(f"Audit log appended to {AUDIT_FILE}")

if __name__ == "__main__":
    create_sample_log()
    analyze_logs()
