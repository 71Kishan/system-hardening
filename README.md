# Secure System Configuration & Hardening Auditor

A Python utility built to automate the auditing of local security baselines, checking administrative access controls, and verifying firewall protection statuses across operating system environments.

## Features
* **Privilege Validation:** Detects whether execution parameters meet administrative thresholds.
* **Cross-Platform Firewall Inspection:** Queries native system firewalls (Windows Defender Firewall / Linux UFW).
* **Compliance Reporting:** Outputs a clear audit log to ensure endpoints adhere to hardening baselines.

## Running the Audit Script
1. Navigate to the project directory:
   ```bash
   cd system-hardening

2. Run the script (elevated privileges recommended for complete inspection):
  ```bash
  python hardener.py
