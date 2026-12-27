# Automated Attack Surface & Remediation Auditor

A Python tool that checks a web server’s HTTP responses for missing
or incorrect security headers. It assigns a severity level, recommends
a fix, and saves the results to `audit_report.txt`.

## Local test results

| Test | Expected findings |
| --- | --- |
| Both headers missing | 1 Low, 1 Medium |
| Incorrect X-Content-Type-Options | 1 Low |
| Both headers set correctly | 0 |
 
## Setup

From the project folder, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

## Run the auditor

## Setup

From the project folder, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

## Run the auditor

```bash
python auditor.py
```

Enter the URL of a server you own or have permission to test. The auditor saves the results to `audit_report.txt`.
