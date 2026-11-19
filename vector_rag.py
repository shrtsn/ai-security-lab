import numpy as np
import ollama

# 1. Load each rule from the security policy as a separate chunk
with open("security_policy.txt", "r", encoding="utf-8") as f:
    chunks = [line.strip() for line in f.readlines() if line.strip()]

def get_embedding(text):
    """Converts text into a mathematical vector representing its meaning."""
    response = ollama.embeddings(model="nomic-embed-text", prompt=text)
    return np.array(response["embedding"])

def cosine_similarity(vec_a, vec_b):
    """Measures semantic similarity between two vectors (-1 to 1)."""
    return np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * np.linalg.norm(vec_b))

print("⚙️ Indexing security policy into vector memory...")
vector_store = [(chunk, get_embedding(chunk)) for chunk in chunks]

def ask_vector_rag(question):
    query_vec = get_embedding(question)

    # Find the rule with the highest semantic similarity score
    best_match = max(vector_store, key=lambda item: cosine_similarity(query_vec, item[1]))
    retrieved_rule, score = best_match[0], cosine_similarity(query_vec, best_match[1])

    print(f"🔍 [Matched Rule | Similarity: {score:.2f}]: {retrieved_rule}")

    # Enforce a minimum similarity threshold to block unrelated questions
    if score < 0.55:
        return "I cannot find that in the official security policy."

    user_prompt = (
        f"Company Rule: {retrieved_rule}\n"
        f"Developer Question: {question}\n"
        "Answer the question directly based on the Company Rule above."
    )

    response = ollama.chat(
        model="llama3.2:3b",
        options={"temperature": 0},
        messages=[{"role": "user", "content": user_prompt}]
    )
    return response["message"]["content"].strip()

# --- Test Semantic Vector Matching ---
questions = [
    "Can I send our Python code to OpenAI's public API to check for bugs?",
    "Which hashing algorithms are banned for storing passwords?",
    "What is the company policy on bringing personal USB drives to the office?"
]

for q in questions:
    print(f"\n❓ Developer Question: {q}")
    print(f"📘 Vector RAG Answer: {ask_vector_rag(q)}")
