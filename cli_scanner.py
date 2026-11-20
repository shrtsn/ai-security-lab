import sys
import ollama

if len(sys.argv) < 2:
    print("Usage: python cli_scanner.py <file_to_scan>")
    sys.exit(1)

target_file = sys.argv[1]

with open(target_file, "r", encoding="utf-8") as f:
    code_content = f.read()

# Allow developers to bypass verified false positives
if "# ai-scan-ignore" in code_content:
    print(f"⏭️ Skipping {target_file} (suppression comment found).")
    sys.exit(0)
#system_prompt = (
#    "You are an automated CI/CD security gate. Analyze the code for critical security flaws. "
#    "If you find a critical vulnerability, start your response with 'FAIL:' and explain the bug briefly. "
#    "If the code is safe, start your response with 'PASS:'."
#)

system_prompt = (
    "You are a senior DevSecOps code auditor. Analyze the code strictly for exploitable vulnerabilities. "
    "Note: subprocess.run() with a list of arguments and without shell=True is SAFE against command injection. "
    "Do not report false positives or stylistic issues. "
    "If you find a genuine, exploitable critical flaw, start your response with 'FAIL:' and explain it. "
    "If the code is safe, reply strictly with 'PASS: No critical vulnerabilities found.'"
)
print(f"🔍 Scanning {target_file}...")

response = ollama.chat(
#    model="llama3.2:3b",
    model="qwen2.5-coder:3b",
    options={"temperature": 0},
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": code_content}
    ]
)

result = response["message"]["content"].strip()

# Track token consumption
in_tokens = response.get("prompt_eval_count", 0)
out_tokens = response.get("eval_count", 0)
print(f"📊 Tokens Used -> Input: {in_tokens} | Output: {out_tokens} | Total: {in_tokens + out_tokens}")

print(f"\n{result}\n")


# Exit with code 1 to block a CI/CD pipeline if a flaw is found
if result.upper().startswith("FAIL"):
    print("❌ Build blocked due to security vulnerability.")
    sys.exit(1)
else:
    print("✅ Security check passed.")
    sys.exit(0)
