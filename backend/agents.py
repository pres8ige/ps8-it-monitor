def compliance_agent(event):
    if event["action"] == "access_payroll" and event["time"] > "22:00":
        return "Violation: Payroll access after hours"
    return "OK"

def anomaly_agent(event):
    if event["cpu"] > 85:
        return "Anomaly: High CPU"
    return "Normal"
