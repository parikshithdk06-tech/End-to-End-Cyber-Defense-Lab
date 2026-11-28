import re
import time

LOG_FILE = "/var/log/auth.log"

print("SSH Security Monitor Started...")
print("Monitoring failed login attempts...\n")

failed_attempts = {}

with open(LOG_FILE, "r") as file:
    file.seek(0, 2)

    while True:
        line = file.readline()

        if not line:
            time.sleep(1)
            continue

        if "Failed password" in line:
            match = re.search(r"from ([0-9.]+)", line)

            if match:
                ip = match.group(1)
                failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

                print("Failed login from:", ip)
                print("Total failures:", failed_attempts[ip])

                if failed_attempts[ip] >= 3:
                    print("WARNING: Multiple failed SSH logins from", ip)
