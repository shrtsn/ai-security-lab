![AI Security Code Scan](https://github.com<your-username>/ai-security-lab/actions/workflows/ai-security-scan.yml/badge.svg)

# 🛡️ Local AI Security Lab & DevSecOps Pipeline

A self-hosted, offline AI security laboratory built with **Python**, **Ollama (`llama3.2:3b` & `qwen2.5-coder:3b`)**, **Git Hooks**, and **GitHub Actions**. This repository demonstrates how to build AI-powered vulnerability scanners, defend AI applications against prompt injection attacks, automate SOAR log remediation, and enforce security gates inside the Software Development Life Cycle (SDLC).

---

## 📂 Project Structure

* `scanner.py` — Basic static code auditor that detects vulnerabilities like SQL Injection.
* `guardrail.py` — Two-stage AI security firewall that blocks prompt injection and roleplay jailbreaks.
* `cli_scanner.py` — Command-line SAST security gate powered by `qwen2.5-coder:3b` with exit codes (`0`/`1`), UTF-8 support, and `# ai-scan-ignore` suppression handling.
* `log_analyzer.py` & `auth.log` — Automated SOAR log analyzer that detects brute-force attacks, identifies confirmed account compromises, and generates ready-to-run Windows/Linux firewall blocking rules.
* `log_analyzer_2.py` — Automated SOAR engine that extracts breach indicators in JSON and generates Windows/Linux firewall blocking rules.
* `app_vul.py` — Sample vulnerable Python script containing an OS Command Injection flaw for local testing (ignored in Git).
* `app_fix_1.py` — Patched script using `ipaddress` validation and parameterized `subprocess.run()`.
* `.github/workflows/ai-security-scan.yml` — Cloud CI/CD pipeline that automatically audits all Python files on every push or pull request.
* `rag_assistant.py` & `security_policy.txt` — Baseline context-grounded policy assistant that answers developer questions from internal security rules.
* `vector_rag.py` — Semantic Vector RAG assistant using `nomic-embed-text` and cosine similarity (`0.55` threshold) to retrieve exact policy rules and block hallucinations.
* `security_suite.py` — Unified CLI dashboard that integrates SAST code auditing, prompt injection guardrails, SOAR log remediation, and Vector RAG policy Q&A into one interactive menu.

* `token_tracker.py` — Shared telemetry utility that automatically captures the active Ollama model name and logs input/output token consumption to `token_usage.csv`.


---

## 🛠️ Complete Environment Setup (Windows D: Drive)

Follow these steps to replicate this offline AI security environment on a Windows machine without filling up the C: drive.

### 1. Configure Ollama on the D: Drive
1. Open **System Properties > Environment Variables** on Windows.
2. Under **User variables**, click **New** and create:
   * **Variable name:** `OLLAMA_MODELS`
   * **Variable value:** `D:\OllamaModels`
3. Download the Windows installer from [ollama.com](https://ollama.com).
4. Open Command Prompt in the download folder and install Ollama onto the D: drive:
   ```cmd
   OllamaSetup.exe /DIR="D:\Ollama"
   ```
5. Pull both local models into your `D:\OllamaModels` folder:
   ```cmd
   ollama run llama3.2:3b
   ```
   *(Type `/exit` once the model loads, then pull the specialized coding model)*:
   ```cmd
   ollama pull qwen2.5-coder:3b
   ```

### 2. Install Python on the D: Drive
1. Download the Windows installer from [python.org/downloads](https://python.org).
2. Run the installer and **check the box** for **Add python.exe to PATH**.
3. Select **Customize installation** > **Next**, and set the install location to:
   ```text
   D:\Python312
   ```
4. If Windows opens the Microsoft Store when typing `python`, go to **Settings > Apps > Advanced app settings > App execution aliases** and turn **Off** both `python.exe` and `python3.exe` App Installers.

### 3. Install and Configure Git
1. Download the Windows installer from [git-scm.com](https://git-scm.com).
2. Run the installer using the default recommended settings (which automatically adds Git to your Windows PATH).
3. Open a fresh Command Prompt and verify the installation:
   ```cmd
   git --version
   ```
4. Configure your Git author name and email:
   ```cmd
   git config --global user.name "Your Name"
   git config --global user.email "your-email@example.com"
   ```

### 4. Set Up the Workspace & Dependencies
1. Open Command Prompt and create the project directory on the D: drive:
   ```cmd
   D:
   mkdir ai-security-lab
   cd ai-security-lab
   ```
2. Install the official Ollama Python library:
   ```cmd
   pip install ollama
   ```

---

## 🚀 Usage Guide

### 1. Run the Standalone Vulnerability Scanner
```cmd
python scanner.py
```

### 2. Test the Prompt Injection Guardrail
```cmd
python guardrail.py
```

### 3. Scan a Specific File via CLI
```cmd
python cli_scanner.py app_vul.py
```
* Returns exit code `1` (`FAIL`) if a critical vulnerability is detected.
* Returns exit code `0` (`PASS`) if the code is safe or contains `# ai-scan-ignore`.

### 4. Run the AI SOAR Log Analyzer
```cmd
python log_analyzer.py 
python log_analyzer_2.py
```
* **What it does:** Reads raw server authentication events from `auth.log` and analyzes them using a structured JSON SOAR prompt.
* **Threat detection:** Correlates repeated failed login attempts with subsequent successful logins from the same IP address to detect confirmed account compromises.
* **Automated remediation:** Outputs the incident severity, compromised account, and ready-to-run firewall blocking commands for Linux (`ufw` / `iptables`) and Windows (`netsh`).

### 5. Run the Semantic Vector RAG Policy Assistant
```cmd
python vector_rag.py
```
* Converts internal security policy rules into mathematical vectors using `nomic-embed-text`.
* Uses cosine similarity to match developer questions to the exact relevant rule and blocks out-of-scope queries below a `0.55` similarity threshold.

### 6. Launch the Unified AI Security Suite (Capstone)
```cmd
python security_suite.py
```
* **Centralized Command Menu:** Provides an interactive terminal dashboard to run all four core AI security modules from a single interface.
* **Integrated Workflows:** Allows engineers to audit Python files (`qwen2.5-coder:3b`), test prompt injection defenses (`llama3.2:3b`), generate SOAR firewall containment rules, and query internal security policies via Vector RAG (`nomic-embed-text`) without switching scripts.

### 7. View Cumulative Token Telemetry
```cmd
python token_tracker.py
```
* **Automatic Model Detection:** Dynamically extracts the active model name (`qwen2.5-coder:3b`, `llama3.2:3b`, etc.) directly from each Ollama API response.
* **Cumulative Reporting:** Appends per-run input, output, and total token counts to `token_usage.csv` (ignored in Git) and prints a cumulative usage summary across all security scans and log analyses.
---

## ⚙️ Automating Security in the SDLC (Git Pre-Commit Hook)

To automatically block vulnerable Python files before every local commit:

1. Initialize Git inside `D:\ai-security-lab`:
   ```cmd
   git init
   ```
2. Create the file `.git\hooks\pre-commit` (with no file extension) and add:
   ```sh
   #!/bin/sh
   echo "Running local AI Security Gate..."

   for file in \$(git diff --cached --name-only --diff-filter=ACM | grep '\.py\$'); do
       python cli_scanner.py "\$file"
       if [ \$? -ne 0 ]; then
           echo "Commit blocked by AI Security Scanner!"
           exit 1
       fi
   done

   exit 0
   ```
3. Stage and commit your code (`git add <file>` followed by `git commit -m "message"`). Any vulnerable Python file will automatically fail the check and block the commit.

---

## ☁️ Cloud CI/CD Security Pipeline (GitHub Actions)

In addition to local pre-commit checks, this repository enforces a second, automated security gate in the cloud using **GitHub Actions** (`.github/workflows/ai-security-scan.yml`). This guarantees that code pushed from any machine—even if local Git hooks are bypassed—is audited before merging.

### 🔄 How the Cloud Pipeline Works
1. **Automatic Triggers:** The workflow runs automatically on every `push` or `pull_request` targeting the `main` branch.
2. **Ephemeral Cloud Environment:** GitHub spins up a clean `ubuntu-latest` runner with Python `3.12` and installs the `ollama` Python SDK.
3. **Headless LLM Provisioning:** The runner installs Ollama in Linux, launches the background inference server (`ollama serve &`), and pulls the `qwen2.5-coder:3b` coding model.
4. **Automated Code Audit:** The pipeline loops through all tracked `.py` files and executes `python cli_scanner.py "$file"`.
5. **Build Enforcement:** If `qwen2.5-coder:3b` detects a critical vulnerability, `cli_scanner.py` exits with status code `1`, immediately failing the CI/CD build and blocking unsafe pull requests.

### 🛡️ Defense-in-Depth SDLC Architecture
* **Layer 1 — Local Pre-Commit Hook:** Catches vulnerabilities instantly on the developer's workstation before code ever leaves the machine.
* **Layer 2 — GitHub Actions CI/CD:** Acts as an independent, tamper-proof cloud verification gate on every commit and pull request.
