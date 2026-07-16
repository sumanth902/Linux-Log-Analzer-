import re
from collections import Counter

LOG_FILE = "logs/auth.log"
REPORT_FILE = "reports/report.txt"

failed_logins = []
successful_logins = []
sudo_users = []
invalid_users = []

try:
    with open(LOG_FILE, "r") as file:
        lines = file.readlines()
except FileNotFoundError:
    print("Error: auth.log file not found!")
    exit()

for line in lines:

    # Failed Login
    if "Failed password" in line:
        ip_match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
        user_match = re.search(r"for (invalid user )?(\w+)", line)

        if ip_match:
            failed_logins.append(ip_match.group(1))

        if user_match:
            invalid = user_match.group(1)
            username = user_match.group(2)

            if invalid:
                invalid_users.append(username)

    # Successful Login
    if "Accepted password" in line:
        ip_match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
        user_match = re.search(r"for (\w+)", line)

        if ip_match and user_match:
            successful_logins.append(
                (user_match.group(1), ip_match.group(1))
            )

    # Sudo Usage
    if "sudo:" in line:
        sudo_match = re.search(r"sudo:\s+(\w+)", line)
        if sudo_match:
            sudo_users.append(sudo_match.group(1))

failed_counter = Counter(failed_logins)

report = []
report.append("========== Linux Log Analyzer Report ==========\n")
report.append(f"Total Log Entries : {len(lines)}\n")
report.append(f"Failed Login Attempts : {len(failed_logins)}\n")
report.append(f"Successful Logins : {len(successful_logins)}\n")
report.append(f"Sudo Commands Used : {len(sudo_users)}\n")
report.append(f"Invalid User Attempts : {len(invalid_users)}\n")
report.append("\n")

report.append("Top Failed Login IPs:\n")
for ip, count in failed_counter.most_common():
    report.append(f"{ip} --> {count} attempts\n")

report.append("\n")

report.append("Successful Login Details:\n")
for user, ip in successful_logins:
    report.append(f"User: {user} | IP: {ip}\n")

report.append("\n")

report.append("Sudo Users:\n")
for user in sudo_users:
    report.append(user + "\n")

report.append("\n")

report.append("Invalid Usernames:\n")
for user in invalid_users:
    report.append(user + "\n")

report.append("\n")

report.append("Possible Brute Force Attacks:\n")
found = False
for ip, count in failed_counter.items():
    if count >= 5:
        found = True
        report.append(f"{ip} --> {count} failed attempts\n")

if not found:
    report.append("No brute force attacks detected.\n")

with open(REPORT_FILE, "w") as file:
    file.writelines(report)

print("===================================")
print(" Linux Log Analyzer Completed")
print(" Report saved to reports/report.txt")
print("===================================")
