import json
import ollama

log_file = "auth.log"

with open(log_file, "r", encoding="utf-8") as f:
    logs = f.read()

system_prompt = (
    "You are an automated SOAR (Security Orchestration, Automation, and Response) engine. "
    "Analyze the server authentication logs below for any IP address with failed logins "
    "followed by an 'Accepted' login (a confirmed breach). "
    "Respond strictly in valid JSON format with these exact keys: "
    "'severity' (string), 'compromised_user' (string), 'attacker_ips' (list of strings), "
    "and 'summary' (string). Do not include markdown formatting or extra text."
)

print(f"📊 Analyzing {log_file} and generating SOAR response...")

response = ollama.chat(
    model="llama3.2:3b",
    options={"temperature": 0},
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": logs}
    ]
)

raw_output = response["message"]["content"].strip()

try:
    incident = json.loads(raw_output)
    print(f"\n🚨 SEVERITY: {incident.get('severity', 'UNKNOWN').upper()}")
    print(f"👤 COMPROMISED ACCOUNT: {incident.get('compromised_user', 'None')}")
    print(f"📝 SUMMARY: {incident.get('summary', '')}")

    attacker_ips = incident.get("attacker_ips", [])
    if attacker_ips:
        print("\n🛡️ Automated Firewall Containment Commands (Ready for Review):")
        for ip in attacker_ips:
            print(f"  [Linux UFW]      sudo ufw deny from {ip} to any")
            print(f"  [Linux iptables] sudo iptables -A INPUT -s {ip} -j DROP")
            print(f"  [Windows Netsh]  netsh advfirewall firewall add rule name=\"Block_{ip}\" dir=in action=block remoteip={ip}")
except json.JSONDecodeError:
    print("\n⚠️ Raw AI Output (JSON parsing fallback):")
    print(raw_output)
