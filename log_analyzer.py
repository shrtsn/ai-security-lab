import ollama

log_file = "auth.log"

with open(log_file, "r", encoding="utf-8") as f:
    logs = f.read()

system_prompt = (
    "You are a Tier-2 SOC (Security Operations Center) Analyst. "
    "Analyze the provided server authentication logs for suspicious activity. "
    "Identify: 1) Any potential brute-force or unauthorized access attempts, "
    "2) The suspicious IP address(es) involved, and "
    "3) Recommended immediate containment actions. Be concise and clear."
)

print(f"📊 Analyzing {log_file} for security threats...")

response = ollama.chat(
    model="llama3.2:3b",
    options={"temperature": 0},
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Analyze these logs:\n\n{logs}"}
    ]
)

print("\n🚨 SOC Incident Summary:")
print(response["message"]["content"])
