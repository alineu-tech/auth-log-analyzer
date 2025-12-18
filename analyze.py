failures = {}

with open("auth.log", "r") as f:
    for line in f:
        parts = line.strip().split()
        ip = parts[2]
        status = parts[3]

        if status == "FAIL":
            if ip not in failures:
                failures[ip] = 0
            failures[ip] += 1

for ip, count in failures.items():
    if count >= 3:
        print(ip, "has", count, "failed logins")
