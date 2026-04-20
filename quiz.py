from .llm import ask_llm

def generate_quiz(topic):
    prompt = f"""
    Generate 5 MCQs on {topic}.
    Format:
    Question
    A)
    B)
    C)
    D)
    Answer:
    """
    return ask_llm(prompt)