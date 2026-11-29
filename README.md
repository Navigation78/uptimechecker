# Uptime Checker

A small Python tool that checks whether my deployed web apps are up. For each URL it prints the status code and response time, and it exits with code 1 if any site is down, so cron or GitHub Actions can detect failures.

## What it checks

- ReadList: https://read-list-platform.vercel.app/
- FortiBank: https://forti-bank.vercel.app/

## Setup

```bash
# 1. Create and activate a virtual environment (Git Bash on Windows)
python -m venv .venv
source .venv/Scripts/activate

# 2. Install dependencies
python -m pip install -r requirements.txt
```

## Usage

```bash
python uptime_checker.py
```

Example output:

```
UP    https://read-list-platform.vercel.app/  status=200  time=1.30s
DOWN  https://example.invalid  status=no response  reason=connection/dns error
```

## How it decides UP or DOWN

- UP: the server answered with a status code below 400.
- DOWN: the server answered with 400 or higher, or did not answer at all.
- No answer is reported with a reason: `timeout`, `ssl error`, or `connection/dns error`.
- Each request gives up after 10 seconds (`TIMEOUT_SECONDS` in the script).

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | All sites are up |
| 1 | At least one site is down |

## Adding or changing sites

Edit the `URLS` list at the top of `uptime_checker.py`.

## Runbook: what to do when a site is DOWN

1. **Read the reason.** The output tells you where to start:
   - `timeout`: the app is slow or hanging. Check the hosting dashboard for errors and resource limits.
   - `connection/dns error`: check the domain, DNS settings, and whether the hosting project still exists.
   - `ssl error`: check that the certificate has not expired or been misconfigured.
   - `status=500` or similar: the server is up but the app is failing. Read the application logs.
2. **Confirm it is not just you.** Open the URL in a browser and run the checker again.
3. **Check the hosting dashboard** (Vercel) for failed deployments or an outage.
4. **Check what changed recently.** If the last deploy broke it, roll back to the previous working deployment.
5. **Fix, then verify.** Run the checker again and confirm exit code 0.
6. **Write a short note** of what failed, why, and how it was fixed.

## Log counter

`count_errors.py` counts lines containing `ERROR` in a log file.

```bash
python count_errors.py sample.log
```

Exit codes: 0 means no errors found, 1 means errors found, 2 means the script was used incorrectly or the file could not be read.