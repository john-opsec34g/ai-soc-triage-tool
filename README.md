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
