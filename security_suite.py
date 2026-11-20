import os
import subprocess
import sys

def print_banner():
    print("\n" + "=" * 55)
    print("🛡️  LOCAL AI SECURITY & DEVSECOPS SUITE (OFFLINE)")
    print("=" * 55)
    print("1. Audit a Python File (qwen2.5-coder:3b SAST)")
    print("2. Test Prompt Injection Firewall (llama3.2:3b)")
    print("3. Run SOAR Log Analyzer & Firewall Generator")
    print("4. Ask Security Policy Assistant (Vector RAG)")
    print("5. View Cumulative Token Usage Summary")
    print("6. Exit")
    print("=" * 55)

while True:
    print_banner()
    choice = input("Select a security module (1-6): ").strip()

    if choice == "1":
        target = input("Enter Python filename to scan (e.g., app_vul.py): ").strip()
        if os.path.exists(target):
            subprocess.run([sys.executable, "cli_scanner.py", target])
        else:
            print(f"❌ File '{target}' not found.")

    elif choice == "2":
        subprocess.run([sys.executable, "guardrail.py"])

    elif choice == "3":
        subprocess.run([sys.executable, "log_analyzer_2.py"])

    elif choice == "4":
        subprocess.run([sys.executable, "vector_rag.py"])

    elif choice == "5":
        subprocess.run([sys.executable, "token_tracker.py"])

    elif choice == "6":
        print("👋 Exiting AI Security Suite. Stay secure!")
        break

    else:
        print("⚠️ Invalid selection. Please choose 1-6.")
