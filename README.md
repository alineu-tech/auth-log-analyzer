# Auth Log Analyzer

A small Python command-line tool that parses authentication logs and flags IP addresses with multiple failed login attempts.

## How it works
- Reads a local authentication log file
- Counts failed login attempts per IP address
- Prints IPs that exceed a configurable failure threshold

## Requirements
- Python 3.x

## How to run

From the project directory:

```bash
python analyze.py --file auth.log --threshold 3

---

## What changed
- Added command-line arguments to make the script configurable
- Removed hardcoded values for file path and threshold

## What I learned
- How to parse structured log data
- How to turn a security idea into a working script
- How to build a simple command-line interface using argparse
- The importance of shipping small, complete tools

