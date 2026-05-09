# 🤖 AI-Powered SOC Alert Triage Tool

> Built by John Victory | Junior SOC Analyst in Training
> GitHub: github.com/john-opsec34g

---

## Overview

A Python-based Security Operations Centre (SOC) triage tool 
that uses Google Gemini AI to analyse security alerts and 
provide structured incident response guidance.

Built to simulate real SOC Tier 1 analyst workflows — the tool 
takes a security alert as input and returns a complete triage 
analysis including verdict, severity, MITRE ATT&CK mapping, 
immediate actions, investigation checklists, and detection 
queries for both Microsoft Sentinel (KQL) and Splunk (SPL).

---

## Why I Built This

As part of my SOC analyst training I wanted to explore how AI 
can assist Tier 1 analysts with alert triage — reducing the 
time spent on initial analysis and ensuring consistent 
documentation of every alert.

This tool demonstrates:
- Understanding of real SOC analyst workflows
- MITRE ATT&CK framework knowledge
- Python scripting and API integration
- Practical application of AI in security operations

---

## Features

- **AI-Powered Analysis** — Google Gemini analyses every alert
- **15 Real-World Attack Scenarios** — Based on actual incidents 
  including WannaCry, SolarWinds, Log4Shell, Cobalt Strike, 
  BlackCat ransomware, and more
- **MITRE ATT&CK Auto-Detection** — Automatically maps alerts 
  to tactics and techniques
- **Session Correlation** — Detects if multiple alerts in a 
  session share IPs, accounts, or indicators
- **Investigation Checklists** — Specific step-by-step 
  checklists generated per alert type
- **KQL Detection Queries** — Microsoft Sentinel queries 
  generated for each alert
- **SPL Detection Queries** — Splunk queries generated for 
  each alert
- **Professional Reports** — Saves both text and HTML reports
- **Random Attack Mode** — AI analyses a surprise scenario 
  for continuous practice

---

## Attack Scenarios Included

| ID | Scenario | Category |
|---|---|---|
| RW-001 | SolarWinds Supply Chain Attack | APT |
| RW-002 | WannaCry Ransomware Propagation | Ransomware |
| RW-003 | Business Email Compromise | Social Engineering |
| RW-004 | Log4Shell RCE Exploitation | Vulnerability |
| RW-005 | Cobalt Strike Beacon C2 | Command and Control |
| RW-006 | DCSync Attack on Domain Controller | Credential Theft |
| RW-007 | AiTM Phishing MFA Bypass | Credential Harvesting |
| RW-008 | Insider Threat Data Exfiltration | Insider Threat |
| RW-009 | Cryptojacking via WordPress | Resource Hijacking |
| RW-010 | Pass-the-Hash Lateral Movement | Lateral Movement |
| RW-011 | SQL Injection Database Breach | Web Application |
| RW-012 | Malicious Macro Spearphishing | Initial Access |
| RW-013 | VPN Zero-Day Exploitation | Zero-Day |
| RW-014 | BlackCat Ransomware Chain | Ransomware |
| RW-015 | AWS S3 Misconfiguration Breach | Cloud Security |

---

## Sample Output

When you run the tool and select a scenario, the AI returns:

VERDICT: True Positive
SEVERITY: Critical
CONFIDENCE: High
MITRE ATT&CK MAPPING:
Technique: T1486 — Data Encrypted for Impact
Tactic: Impact
THREAT ASSESSMENT:
This alert represents an active ransomware infection...
IMMEDIATE ACTIONS:
Immediately isolate FILE-SERVER-01 from the network
Identify all network shares accessible from this machine
Check if backup systems are reachable from infected machine
...
ESCALATE TO TIER 2: Yes
REASON: Active ransomware encryption requires senior analyst
IOCs TO DOCUMENT:
Process: svchost32.exe
Path: C:\Users\Admin\AppData\Local\Temp\svchost32.exe
SENTINEL KQL QUERY:
SecurityEvent
| where EventID == 4688
| where NewProcessName contains "svchost32"

---

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python 3 | Core programming language |
| Google Gemini API | AI analysis engine (free tier) |
| google-generativeai | Python library for Gemini |
| MITRE ATT&CK | Attack classification framework |
| Microsoft Sentinel KQL | Detection query generation |
| Splunk SPL | Detection query generation |

---

## Installation

**Step 1 — Clone the repository**
```bash
git clone https://github.com/john-opsec34g/ai-soc-triage-tool
cd ai-soc-triage-tool
```

**Step 2 — Install required library**
```bash
pip install google-generativeai
```

**Step 3 — Get your free Gemini API key**
- Go to aistudio.google.com
- Sign in with Gmail
- Click Get API Key
- Copy your key

**Step 4 — Add your API key**
Open soc_triage_v3.py and replace:
```python
API_KEY = "PASTE_YOUR_API_KEY_HERE"
```
with your actual key.

**Step 5 — Run the tool**
```bash
python soc_triage_v3.py
```

---

## How to Use

**Option 1 — Custom Alert**
Select option 1 and paste any real or simulated security alert.
The AI analyses it and returns full triage guidance.

**Option 2 — Real-World Scenarios**
Select option 2 to choose from 15 scenarios based on real
incidents. Each scenario is analysed by AI automatically.

**Option 3 — Random Attack Mode**
Select option 3 for a surprise scenario — good for daily
practice without knowing the attack type in advance.

**Option 4 — Session Summary**
View all alerts triaged in the current session with verdicts.

---

## MITRE ATT&CK Coverage

This tool provides detection and analysis guidance for
techniques across these MITRE ATT&CK tactics:

- Initial Access
- Execution
- Persistence
- Privilege Escalation
- Defense Evasion
- Credential Access
- Discovery
- Lateral Movement
- Collection
- Command and Control
- Exfiltration
- Impact

---

## Connection to My SOC Portfolio

This tool was built alongside my hands-on SOC investigation
portfolio. The same attack techniques covered in my
CyberDefenders investigations are represented as scenarios
in this tool:

- LLMNR/NBT-NS Poisoning — from MNR & NBT-NS Investigation
- Pass-the-Hash — from Active Directory Lab
- Phishing Kit Analysis — from GrabThePhisher Investigation
- Malware C2 Communication — from DanaBot Investigation
- Process Injection — from Amadey Trojan Memory Forensics

View my full investigation portfolio:
github.com/john-opsec34g/soc-analyst-labs

---

## What I Learned Building This

- How to integrate Python with AI APIs
- How AI can assist but not replace human SOC analysts
- The importance of structured triage documentation
- How the same attack appears differently across log sources
- How to generate detection queries from attack descriptions

---

## Author

**John Victory**
Junior SOC Analyst in Training | Nigeria

Certifications: SC-200 | AZ-500 | AZ-900 | SC-100 |
Cisco CyberOps | Security+ | Network+ | ISC2 CC

Portfolio: github.com/john-opsec34g
LinkedIn: linkedin.com/in/john-victory

---

## Disclaimer

This tool is built for educational and defensive security
purposes only. All attack scenarios are based on publicly
documented incidents for learning purposes. No real systems
were harmed in the creation of this tool.
**Step 1 — Clone the repository**
```bash
git clone https://github.com/john-opsec34g/ai-soc-triage-tool
cd ai-soc-triage-tool
