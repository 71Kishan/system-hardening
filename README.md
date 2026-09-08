# Secure System Configuration & Hardening Auditor

A Python utility for auditing local security-baseline checks across Windows and Linux environments, including administrative/root privileges, operating-system information, and firewall protection status.

## Features

- **Privilege validation:** Detects whether the script is running with Windows administrator or Unix root privileges.
- **Firewall inspection:** Checks Windows Defender Firewall profiles through `netsh` and Linux UFW status through `ufw`.
- **OS detection:** Reports the target operating system and release information.
- **Audit reporting:** Produces a timestamped terminal report with clear pass/warning results.
- **Cross-platform logic:** Uses OS-specific checks while maintaining a common audit workflow.

## Technical Focus

**Python · Windows Security · Linux Security · Firewall Auditing · Privilege Checks · System Hardening · Compliance-Oriented Scripting**

## Getting Started

### Prerequisites

- Python 3.x
- Elevated privileges are recommended for complete inspection
- On Linux, UFW should be available for firewall-status checks

### Run the audit

```bash
git clone https://github.com/71Kishan/system-hardening.git
cd system-hardening
python hardener.py
```

## Project Structure

```text
system-hardening/
├── hardener.py     # Security and hardening audit logic
├── hardener.png    # Example audit output
└── README.md       # Project documentation
```
