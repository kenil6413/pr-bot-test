# pr-bot-test

Test repository for **PR Security Bot**, our CS6620 cloud project that scans every pull request for security issues on AWS and reports the result back on the pull request.

This repository holds a small Python program and two open pull requests: one with clean code and one with known vulnerabilities. Pushing to either pull request triggers a scan, which makes this repository the input for testing and demonstrating the bot.

Main project: [pr-security-bot-infra](https://github.com/deeyanvadwala/pr-security-bot-infra)

---

## Contents

| Branch / PR | File | Purpose |
| --- | --- | --- |
| `main` | `app.py` | A minimal program the pull requests build on |
| PR #1 · *Add add function to sum two numbers* | `app.py` | **Clean change**, expected to **PASS** |
| PR #2 · *Implement run and hash_password functions* | `run_cmd.py` | **Intentionally vulnerable**, expected to **FAIL** |

## Expected results

**PR #1: PASS**

No findings. The `pr-security-bot` check turns green and the bot comments with 0 HIGH, 0 MEDIUM and 0 LOW findings.

**PR #2: FAIL**

| Severity | Rule | Location | Issue |
| --- | --- | --- | --- |
| HIGH | B602 | `run_cmd.py:6` | `subprocess.call` with `shell=True` on a command built from user input (command injection, CWE-78) |
| HIGH | B324 | `run_cmd.py:10` | MD5 used for password hashing (weak hash, CWE-327) |
| LOW | B404 | `run_cmd.py:1` | Import of the `subprocess` module |

Two HIGH findings fail the pull request, so the check turns red and the bot comments with the table above and a link to the full report.

## Triggering a scan

Push any commit to the branch of PR #1 or PR #2, for example by editing a file in the GitHub web editor and choosing **Commit directly to the branch**. Within about a second the pull request shows a pending check, and the result is posted in about 30 seconds.

The repository is connected to the bot through a webhook (**Settings → Webhooks**) that sends **Pull request** events to the bot's API Gateway endpoint, signed with a shared secret.

## Please note

- **Do not merge PR #2.** Its code is deliberately insecure and exists only to test the scanner.
- **Keep both pull requests open.** Scans are triggered by updates to open pull requests.
- The bot's comments appear under the account that owns the scanning token.

## Team

Group 25 · Kenil Patel, Deeyan Vadwala · CS6620 Fundamentals of Cloud Computing, Northeastern University
