import streamlit as st
from modules.explain import explain_topic
from modules.notes import generate_notes
from modules.quiz import generate_quiz
from modules.weakness import save_weak_topic, get_weak_topics

st.title("🧠 AI Study Assistant")

option = st.selectbox("Choose Feature", [
    "Explain",
    "Explain (ELI5)",
    "Notes",
    "Quiz",
    "Weak Topics"
])

user_input = st.text_input("Enter Topic")

if st.button("Run"):

    if option == "Explain":
        st.write(explain_topic(user_input))

    elif option == "Explain (ELI5)":
        st.write(explain_topic(user_input, "eli5"))

    elif option == "Notes":
        st.write(generate_notes(user_input))

    elif option == "Quiz":
        st.write(generate_quiz(user_input))

    elif option == "Weak Topics":
        save_weak_topic(user_input)
        st.write(get_weak_topics())