import json

with open("alerts.json", "r") as file:
    alerts = json.load(file)

for alert in alerts:
    risk_score = 0

    if alert["failed_attempts"] > 10:
        risk_score += 50

    if alert["country"] != "Norway":
        risk_score += 30

    if not alert["mfa"]:
        risk_score += 20

    print("\nLogin Alert")
    print("-------------------")
    print(f"IP Address: {alert['ip']}")
    print(f"Country: {alert['country']}")
    print(f"Failed Attempts: {alert['failed_attempts']}")
    print(f"MFA Enabled: {alert['mfa']}")
    print(f"Risk Score: {risk_score}")

    if risk_score >= 70:
        print("HIGH RISK LOGIN DETECTED")
    elif risk_score >= 40:
        print("MEDIUM RISK LOGIN")
    else:
        print("LOW RISK LOGIN")