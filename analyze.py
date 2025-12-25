import argparse
parser = argparse.ArgumentParser(description="Analyze auth logs for failed login attempts")
parser.add_argument("--file", required=True, help="Path to auth log file")
parser.add_argument("--threshold", type=int, required=True, help="Failure threshold")

args = parser.parse_args()

failures = {}

with open(args.file, "r") as f:
    for line in f:
        parts = line.strip().split()
        ip = parts[2]
        status = parts[3]

        if status == "FAIL":
            if ip not in failures:
                failures[ip] = 0
            failures[ip] += 1

for ip, count in failures.items():
    if count >= args.threshold:
        print(ip, "has", count, "failed logins")
