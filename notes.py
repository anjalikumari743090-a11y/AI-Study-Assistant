from .llm import ask_llm

def generate_notes(topic):
    prompt = f"Create structured study notes for: {topic}"
    return ask_llm(prompt)