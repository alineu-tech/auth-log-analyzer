# Auth Log Analyzer

A small Python script that parses authentication logs and flags IP addresses with multiple failed login attempts.

## How it works
- Reads a local auth.log file
- Counts failed login attempts per IP
- Prints IPs that exceed a failure threshold

## How to run
```bash
python analyze.py


## What I learned
- How to parse structured log data
- How to turn a security idea into a working script
- The importance of shipping small, complete tools
