logs = [
    "INFO: Successful login from 10.0.0.1",
    "WARNING: Failed login from 192.168.1.10",
    "WARNING: Failed login from 192.168.1.11",
    "INFO: Successful login from 10.0.0.5",
    "WARNING: Failed login from 192.168.1.10"
]

failed_attempts = {}

for log in logs:
    if "Failed login" in log:
        ip = log.split("from ")[1]

        if ip in failed_attempts:
            failed_attempts[ip] += 1
        else:
            failed_attempts[ip] = 1

print("Suspicious Activity Report")
print("-------------------------")

for ip, count in failed_attempts.items():
    if count >= 2:
        print(f"ALERT: {ip} has {count} failed login attempts")