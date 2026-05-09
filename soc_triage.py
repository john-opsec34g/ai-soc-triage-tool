# ============================================================
# AI-POWERED SOC ALERT TRIAGE TOOL
# Built by John Victory
# GitHub: github.com/john-opsec34g
# ============================================================

import google.generativeai as genai
from datetime import datetime
import os

# ── STEP 1: PASTE YOUR API KEY BETWEEN THE QUOTES BELOW ──
API_KEY = "AIzaSyBz_0sLuM7i30yroJbWbsTok7U4d5WK0Ek"

# ── STEP 2: SET UP THE AI MODEL ──
genai.configure(api_key=API_KEY)

try:
    model = genai.GenerativeModel('gemini-1.5-flash')
except:
    model = genai.GenerativeModel('gemini-pro')

# ============================================================
# MITRE ATT&CK QUICK REFERENCE TABLE
# Maps common alert keywords to known attack techniques
# ============================================================
MITRE_TABLE = {
    "4625":       "T1110   — Brute Force / Credential Stuffing",
    "4769":       "T1558.003 — Kerberoasting",
    "4698":       "T1053.005 — Scheduled Task Persistence",
    "7045":       "T1570   — Lateral Tool Transfer (PsExec)",
    "1102":       "T1070.001 — Security Log Cleared",
    "4624":       "T1078   — Valid Accounts",
    "4648":       "T1550.002 — Pass-the-Hash",
    "llmnr":      "T1557.001 — LLMNR/NBT-NS Poisoning",
    "phishing":   "T1566   — Phishing",
    "powershell": "T1059.001 — PowerShell Execution",
    "mimikatz":   "T1003   — OS Credential Dumping",
    "ransomware": "T1486   — Data Encrypted for Impact",
    "exfil":      "T1041   — Exfiltration Over C2 Channel",
    "dga":        "T1568.002 — DGA Command and Control",
    "persistence":"T1547   — Boot/Logon Autostart",
}

def find_mitre_technique(alert_text):
    """
    Automatically detects which MITRE technique applies
    based on keywords in the alert
    """
    lower_text = alert_text.lower()
    for keyword, technique in MITRE_TABLE.items():
        if keyword in lower_text:
            return technique
    return "Unknown — AI will determine from context"

# ============================================================
# CORE AI TRIAGE FUNCTION
# This sends your alert to Google Gemini AI for analysis
# ============================================================
def analyse_alert(alert_text):
    """
    Sends the alert to AI and gets a structured triage response
    """
    mitre_technique = find_mitre_technique(alert_text)

    # This is the instruction we give the AI
    prompt = f"""
You are a highly experienced SOC Tier 1 Analyst with 5 years 
of incident response experience. Your job is to triage this 
security alert quickly and accurately.

THE ALERT:
{alert_text}

INITIAL MITRE HINT: {mitre_technique}

Analyse this alert and respond using EXACTLY this format.
Do not skip any section. Be specific and practical.

═══════════════════════════════════════
VERDICT: [Write one of these exactly: True Positive / False Positive / Requires Further Investigation]
SEVERITY: [Write one of these exactly: Critical / High / Medium / Low / Informational]  
CONFIDENCE: [Write one of these exactly: High / Medium / Low]
═══════════════════════════════════════

MITRE ATT&CK MAPPING:
Technique: [Technique ID and full name]
Tactic: [Which MITRE tactic category this falls under]

═══════════════════════════════════════
ANALYSIS:
[Write 3-4 sentences explaining exactly why you reached this verdict.
Be specific — reference the exact details from the alert.
Explain what the attacker is likely trying to do.]

═══════════════════════════════════════
IMMEDIATE ACTIONS (Do these right now):
1. [Most urgent first action — be very specific]
2. [Second action]
3. [Third action]
4. [Optional fourth action if needed]

═══════════════════════════════════════
ESCALATE TO TIER 2: [Yes / No]
REASON FOR ESCALATION DECISION: [Explain specifically why you are or are not escalating]

═══════════════════════════════════════
IOCs TO DOCUMENT:
[List every IP address, username, file path, domain, hash, 
or service name mentioned in the alert that should be recorded as IOCs]

═══════════════════════════════════════
SENTINEL KQL DETECTION QUERY:
[Write one practical KQL query that would help investigate 
this further in Microsoft Sentinel. Make it specific to this alert.]

═══════════════════════════════════════
ANALYST NOTES:
[Any additional context, patterns to watch for, or things 
that would help the next analyst who picks up this ticket]
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as error:
        return f"""
ERROR: Could not connect to AI
Reason: {str(error)}

TROUBLESHOOTING:
1. Check your internet connection
2. Verify your API key is correct in the API_KEY line at the top
3. Make sure you copied the full API key from aistudio.google.com
4. Try running the tool again
"""

# ============================================================
# REPORT SAVING FUNCTION
# Saves your triage results as a professional text file
# ============================================================
def save_triage_report(alert, analysis):
    """
    Saves the complete triage report to a file
    """
    timestamp_display = datetime.now().strftime('%Y-%m-%d at %H:%M:%S')
    timestamp_file = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"SOC_Triage_Report_{timestamp_file}.txt"

    report_content = f"""
╔══════════════════════════════════════════════════════════╗
║           SOC ALERT TRIAGE REPORT                        ║
║           AI-Assisted Analysis                           ║
╚══════════════════════════════════════════════════════════╝

Analyst:    John Victory
Date/Time:  {timestamp_display}
Tool:       AI SOC Triage v1.0
Portfolio:  github.com/john-opsec34g

══════════════════════════════════════════════════════════
ORIGINAL ALERT SUBMITTED FOR TRIAGE:
══════════════════════════════════════════════════════════
{alert}

══════════════════════════════════════════════════════════
AI TRIAGE ANALYSIS AND RECOMMENDATIONS:
══════════════════════════════════════════════════════════
{analysis}

══════════════════════════════════════════════════════════
END OF REPORT
══════════════════════════════════════════════════════════
"""

    with open(filename, 'w', encoding='utf-8') as report_file:
        report_file.write(report_content)

    print(f"\n✅ Report successfully saved as: {filename}")
    print(f"   Location: Your ai-soc-triage folder")
    return filename

# ============================================================
# SAMPLE ALERTS FOR TESTING
# Use these to test the tool before using real alerts
# ============================================================
SAMPLE_ALERTS = {
    "1": {
        "title": "Brute Force Attack on Domain Controller",
        "description": "47 failed logins in 8 minutes at 3 AM",
        "alert": """
ALERT TYPE: Multiple Failed Authentication Attempts
Event ID: 4625 — Account Failed to Log On

Details:
- Account targeted: jsmith
- Source IP address: 192.168.43.50
- Number of failed attempts: 47
- Time window: 8 minutes
- Time of occurrence: 3:17 AM on Sunday morning
- Target system: DC01 (Primary Domain Controller)
- User jsmith last successful login: 5 days ago from IP 192.168.1.20
- IP 192.168.43.50 has never appeared in logs before
- No successful login occurred after the failures
"""
    },
    "2": {
        "title": "PsExec Lateral Movement Detected",
        "description": "Service PSEXESVC installed at 2:45 AM",
        "alert": """
ALERT TYPE: Suspicious Service Installation
Event ID: 7045 — A New Service Was Installed

Details:
- Service name: PSEXESVC
- Service file path: C:\\Windows\\PSEXESVC.exe
- Service installed by account: labadmin
- Source machine IP: 192.168.43.30
- Target machine: FILE-SERVER-01
- Time of installation: 2:45 AM
- labadmin has never installed services before in 18 months of logs
- labadmin account is assigned to IT helpdesk — should not access file servers
- No scheduled maintenance window was active at this time
"""
    },
    "3": {
        "title": "Suspected Data Exfiltration",
        "description": "4.7GB transferred to unknown external IP at night",
        "alert": """
ALERT TYPE: Large Volume Outbound Data Transfer
Source: Network DLP Monitoring

Details:
- Source machine: WORKSTATION07
- User account: mjones
- Destination IP: 45.33.32.156
- Total data transferred: 4.7 Gigabytes
- Protocol: HTTPS (port 443)
- Time started: 11:47 PM
- Duration: 23 minutes
- Destination IP has never been seen in previous 6 months of logs
- mjones works in Finance department with access to payroll and invoicing data
- mjones normally works 9 AM to 5 PM — this occurred at 11:47 PM
- No VPN or remote work authorisation on file for mjones tonight
"""
    },
    "4": {
        "title": "Kerberoasting Attack in Progress",
        "description": "200 service ticket requests with weak encryption",
        "alert": """
ALERT TYPE: Suspicious Kerberos Activity
Event ID: 4769 — Kerberos Service Ticket Requested

Details:
- Requesting user account: jsmith
- Service account targeted: svc_backup
- Service Principal Name: HTTP/backup.lab.local
- Ticket encryption type: 0x17 (RC4-HMAC — weak encryption)
- Source IP: 192.168.43.20
- Time: 9:15 AM this morning
- Number of ticket requests for svc_backup today: 200
- Normal daily ticket requests for this service: 1-3
- svc_backup account password last changed: 3 years ago
- svc_backup has Domain Admin equivalent privileges
- jsmith is a standard user with no admin rights
"""
    },
    "5": {
        "title": "Active Ransomware Infection",
        "description": "847 files encrypted in 4 minutes at 1 AM",
        "alert": """
CRITICAL ALERT: Ransomware Behaviour Detected
Source: Endpoint Detection and Response (EDR)

Details:
- Infected system: FILE-SERVER-01
- Files modified: 847 files in under 4 minutes
- File extension pattern: All .docx .xlsx .pdf changed to .locked
- Process responsible: svchost32.exe (note: fake — not legitimate svchost)
- Malicious process location: C:\\Users\\Admin\\AppData\\Local\\Temp\\svchost32.exe
- Time detected: 1:23 AM
- No active user session at time of incident
- FILE-SERVER-01 has 12 network shares mapped by other machines
- Backup system (BACKUP-01) is accessible from FILE-SERVER-01
- Antivirus on this machine was disabled 2 hours before this alert
"""
    }
}

# ============================================================
# MAIN PROGRAM — THIS IS WHAT RUNS WHEN YOU START THE TOOL
# ============================================================
def run_tool():
    """
    Main function that runs the tool interface
    """
    # Clear the screen for a clean start
    os.system('cls' if os.name == 'nt' else 'clear')

    # Display the welcome banner
    print("""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        AI-POWERED SOC ALERT TRIAGE TOOL                 ║
║                                                          ║
║   Analyst:   John Victory                               ║
║   GitHub:    github.com/john-opsec34g                   ║
║   AI Model:  Google Gemini                              ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
""")

    # Check if API key has been set
    if API_KEY == "PASTE_YOUR_API_KEY_HERE":
        print("⚠️  WARNING: You have not set your API key yet!")
        print("   Open soc_triage.py and replace PASTE_YOUR_API_KEY_HERE")
        print("   with your actual key from aistudio.google.com")
        print()
        input("Press Enter to continue anyway (tool will not work without key)...")

    # Main menu loop
    while True:
        print("\n" + "─"*58)
        print("  WHAT WOULD YOU LIKE TO DO?")
        print("─"*58)
        print("  1 → Triage my own custom alert")
        print("  2 → Test with sample alerts (recommended first)")
        print("  3 → Exit the tool")
        print("─"*58)

        user_choice = input("\n  Type 1, 2, or 3 and press Enter: ").strip()

        # ── OPTION 1: CUSTOM ALERT ──────────────────────────
        if user_choice == "1":
            print("\n" + "─"*58)
            print("  CUSTOM ALERT TRIAGE")
            print("─"*58)
            print("\n  Paste your alert details below.")
            print("  When you are finished, press ENTER twice.\n")

            alert_lines = []
            consecutive_empty = 0

            while consecutive_empty < 2:
                line = input()
                if line == "":
                    consecutive_empty += 1
                else:
                    consecutive_empty = 0
                    alert_lines.append(line)

            typed_alert = "\n".join(alert_lines).strip()

            if typed_alert:
                print("\n⏳ Sending alert to AI for analysis...")
                print("   Please wait — this takes 5-15 seconds...\n")

                ai_result = analyse_alert(typed_alert)

                print("\n" + "═"*58)
                print("  TRIAGE COMPLETE — RESULTS:")
                print("═"*58)
                print(ai_result)
                print("═"*58)

                save_choice = input("\n  Save this as a report file? (y/n): ").strip().lower()
                if save_choice == 'y':
                    save_triage_report(typed_alert, ai_result)

            else:
                print("\n  No alert was entered. Returning to menu.")

        # ── OPTION 2: SAMPLE ALERTS ─────────────────────────
        elif user_choice == "2":
            print("\n" + "─"*58)
            print("  SAMPLE ALERT TEST MODE")
            print("─"*58)
            print("\n  Choose a sample alert to test:\n")

            for key, sample in SAMPLE_ALERTS.items():
                print(f"  {key} → {sample['title']}")
                print(f"      ({sample['description']})")
                print()

            sample_choice = input("  Type the number (1-5) and press Enter: ").strip()

            if sample_choice in SAMPLE_ALERTS:
                chosen = SAMPLE_ALERTS[sample_choice]

                print(f"\n  Selected: {chosen['title']}")
                print("\n" + "─"*58)
                print("  ALERT DETAILS:")
                print("─"*58)
                print(chosen['alert'])

                input("\n  Press Enter to send this alert to AI for analysis...")

                print("\n⏳ AI is analysing the alert...")
                print("   Please wait — this takes 5-15 seconds...\n")

                ai_result = analyse_alert(chosen['alert'])

                print("\n" + "═"*58)
                print(f"  TRIAGE RESULT: {chosen['title']}")
                print("═"*58)
                print(ai_result)
                print("═"*58)

                save_choice = input("\n  Save this as a report file? (y/n): ").strip().lower()
                if save_choice == 'y':
                    save_triage_report(chosen['alert'], ai_result)

            else:
                print("\n  Invalid selection. Please choose 1 through 5.")

        # ── OPTION 3: EXIT ──────────────────────────────────
        elif user_choice == "3":
            print("\n" + "═"*58)
            print("  Exiting AI SOC Triage Tool.")
            print("  Stay alert. Stay vigilant.")
            print("═"*58 + "\n")
            break

        else:
            print("\n  Invalid choice. Please type 1, 2, or 3.")

# ── START THE TOOL ──────────────────────────────────────────
if __name__ == "__main__":
    run_tool()