from .llm import ask_llm

def explain_topic(prompt, mode="normal"):
    if mode == "eli5":
        prompt = f"Explain like I am 5 years old: {prompt}"
    else:
        prompt = f"Explain clearly: {prompt}"

    return ask_llm(prompt)