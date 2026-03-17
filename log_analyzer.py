# SOC Log Analyzer
# Detects suspicious failed login attempts from logs

log_file = "sample_logs.txt"

failed_attempts = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed login attempt" in line:
            ip = line.split()[-1]

            if ip not in failed_attempts:
                failed_attempts[ip] = 1
            else:
                failed_attempts[ip] += 1

print("------ SOC Alert Report ------")

for ip, count in failed_attempts.items():
    if count >= 3:
        print(f"⚠️ Suspicious activity detected!")
        print(f"IP Address: {ip}")
        print(f"Failed Attempts: {count}")
        print("Possible Attack: Brute Force\n")
