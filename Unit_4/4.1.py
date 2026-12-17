
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
import re

logs = [
    "2026-12-01 10:00:00 INFO Server started successfully",
    "2026-12-01 10:05:00 INFO User logged in",
    "2026-12-01 10:10:00 WARNING High memory usage",
    "2026-12-01 10:15:00 ERROR Database connection failed",
    "2026-12-01 10:20:00 INFO Database connected",
    "2026-12-01 10:25:00 INFO Request received",
    "2026-12-01 10:30:00 WARNING Slow response detected",
    "2026-12-01 10:35:00 ERROR File not found",
    "2026-12-01 10:40:00 INFO User logged out",
    "2026-12-01 10:45:00 INFO Backup started",
    "2026-12-01 10:50:00 INFO Backup completed",
    "2026-12-01 10:55:00 ERROR Network connection failed",
    "2026-12-01 11:00:00 WARNING CPU usage high",
    "2026-12-01 11:05:00 INFO Server running normally",
    "2026-12-01 11:10:00 INFO New request received",
    "2026-12-01 11:15:00 ERROR Access denied",
    "2026-12-01 11:20:00 INFO User logged in",
    "2026-12-01 11:25:00 WARNING Disk space low",
    "2026-12-01 11:30:00 INFO Process completed",
    "2026-12-01 11:35:00 ERROR Server timeout"
]

# Create sample log file
with open("server.log", "w") as file:
    file.write("\n".join(logs))

# Read log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r'\b\w+\b', content.lower())

print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", len(content))

# Count severity levels
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}

for line in lines:
    for level in levels:
        if level in line:
            levels[level] += 1

print("\nSeverity Report:")
for level, count in levels.items():
    print(level, ":", count)

# Top 5 frequent words
common = Counter(words).most_common(5)
print("\nTop 5 Frequent Words:")
for word, count in common:
    print(word, ":", count)

# Generate report
with open("report.txt", "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("Total Lines: " + str(len(lines)) + "\n")
    file.write("Total Words: " + str(len(words)) + "\n")
    file.write("Total Characters: " + str(len(content)) + "\n")

    file.write("\nSeverity Report:\n")
    for level, count in levels.items():
        file.write(level + ": " + str(count) + "\n")

    file.write("\nTop 5 Frequent Words:\n")
    for word, count in common:
        file.write(word + ": " + str(count) + "\n")

# Append execution timestamp
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print("\nReport saved in report.txt")
print("Audit log updated in audit.txt")
