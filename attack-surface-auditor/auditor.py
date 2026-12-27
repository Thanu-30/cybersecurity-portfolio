import requests

url = input("Enter the URL to audit: ").strip()
findings = []

try:
    response = requests.get(url, timeout=5)
except requests.RequestException:
    print("Could not connect to the server")
else:
    value = response.headers.get("X-Content-Type-Options")

    if value is None:
        print("X-Content-Type-Options missing")
        findings.append({
            "header": "X-Content-Type-Options",
            "severity": "Low",
            "recommendation": "Set X-Content-Type-Options to nosniff."
        })
    elif value.strip().lower() == "nosniff":
        print("X-Content-Type-Options set to nosniff")
    else:
        print("X-Content-Type-Options present, but value needs review")
        findings.append({
            "header": "X-Content-Type-Options",
            "severity": "Low",
            "recommendation": "Set X-Content-Type-Options to nosniff."
        })

    if "Content-Security-Policy" not in response.headers:
        print("Content-Security-Policy missing")
        findings.append({
            "header": "Content-Security-Policy",
            "severity": "Medium",
            "recommendation": "Define which sources the browser can load."
        })
    else:
        print("Content-Security-Policy:",
              response.headers["Content-Security-Policy"])

    medium_count = sum(
        1 for finding in findings if finding["severity"] == "Medium"
    )

    print("\n--- Audit Summary ---")
    print("Total findings:", len(findings))

    for finding in findings:
        print(finding["header"], "-", finding["severity"])

    print("Medium findings:", medium_count)

    with open("audit_report.txt", "w", encoding="utf-8") as file:
        file.write("--- Audit Summary ---\n")
        file.write(f"Total findings: {len(findings)}\n\n")

        for finding in findings:
            file.write(f'{finding["header"]} - {finding["severity"]}\n')
            file.write(f'Recommendation: {finding["recommendation"]}\n\n')

        file.write(f"Medium findings: {medium_count}\n")

    print("Report saved to audit_report.txt")
