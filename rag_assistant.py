import ollama

policy_file = "security_policy.txt"

with open(policy_file, "r", encoding="utf-8") as f:
    policy_context = f.read()

def ask_policy_bot(question):
  #  system_prompt = (
  #      "You are a helpful Security Policy Assistant. "
  #      "Answer the user's question using ONLY the Official Policy provided in the prompt. "
  #      "Quote the relevant rule number in your answer. "
  #      "Only if the topic is completely absent from the policy, reply: 'I cannot find that in the official security policy.'"
  # )
    

    system_prompt = (
        "You are a helpful Security Policy Assistant. "
        "Answer the user's question using ONLY the Official Policy provided in the prompt. "
        "Apply the rules logically to specific examples (e.g., OpenAI or ChatGPT are external public AI APIs). "
        "Quote the relevant rule number in your answer. "
        "Only if the topic is completely absent from the policy, reply: 'I cannot find that in the official security policy.'"
    )

    user_prompt = (
        f"--- OFFICIAL POLICY ---\n{policy_context}\n\n"
        f"--- QUESTION ---\n{question}"
    )

    response = ollama.chat(
        model="llama3.2:3b",
        options={"temperature": 0},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    return response["message"]["content"].strip()

# --- Test the Policy Assistant ---
questions = [
    "Can I send our Python code to OpenAI's public API to check for bugs?",
    "How fast do we need to patch a Critical vulnerability, and can we use MD5 for passwords?",
    "What is the company policy on bringing personal USB drives to the office?"
]

for q in questions:
    print(f"\n❓ Developer Question: {q}")
    print(f"📘 Policy Answer:\n{ask_policy_bot(q)}")
