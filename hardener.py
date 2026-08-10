import os
import platform
import subprocess
import sys
from datetime import datetime

def check_admin_privileges():
    """
    Checks if the script is running with administrative/root privileges.
    """
    try:
        if platform.system().lower() == "windows":
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        else:
            return os.geteuid() == 0
    except Exception:
        return False

def check_firewall_status():
    """
    Checks the status of the local firewall based on the operating system.
    """
    os_name = platform.system().lower()
    try:
        if os_name == "windows":
            result = subprocess.run(["netsh", "advfirewall", "show", "allprofiles", "state"], 
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            return "ON" in result.stdout.upper() or "STATE" in result.stdout.upper()
        elif os_name == "linux":
            result = subprocess.run(["ufw", "status"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            return "active" in result.stdout.lower()
        else:
            return "Unknown OS"
    except Exception as e:
        return f"Error checking firewall: {e}"

def audit_system():
    """
    Performs baseline system checks for hardening verification.
    """
    print("=" * 60)
    print(f" SYSTEM HARDENING & COMPLIANCE AUDIT")
    print(f" Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # 1. Privilege Check
    is_admin = check_admin_privileges()
    print(f"[*] Root/Administrator Privileges : {'PASSED [YES]' if is_admin else 'WARNING [NO - Run as Admin for full audit]'}")
    
    # 2. Operating System Info
    print(f"[*] Operating System Target        : {platform.system()} {platform.release()}")
    
    # 3. Firewall Status Check
    fw_status = check_firewall_status()
    print(f"[*] Local Firewall Status          : {fw_status}")
    
    print("-" * 60)
    print("[*] Audit complete. Review any warnings prior to deployment.")

if __name__ == "__main__":
    audit_system()
