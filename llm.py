import ollama

def ask_llm(prompt):
    response = ollama.chat(
        model='phi',   # 👈 CHANGE THIS ONLY
        messages=[{'role': 'user', 'content': prompt}]
    )
    return response['message']['content']