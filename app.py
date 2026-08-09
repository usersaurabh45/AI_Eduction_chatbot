import os
import streamlit as st

from dotenv import load_dotenv
from chatbot import EducationAIChatbot


# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Education AI Chatbot",
    page_icon="🎓",
    layout="centered"
)


# -----------------------------
# TITLE
# -----------------------------

st.title("🎓 Education AI Chatbot")

st.write(
    "Paste any educational text or ask any question. "
    "I will explain it and give examples."
)


# -----------------------------
# CHECK API KEY
# -----------------------------

if not API_KEY:

    st.error(
        "OPENAI_API_KEY not found. "
        "Please add it to your .env file."
    )

    st.stop()


# -----------------------------
# CREATE CHATBOT
# -----------------------------

if "chatbot" not in st.session_state:

    st.session_state.chatbot = EducationAIChatbot(
        API_KEY
    )


# -----------------------------
# CHAT HISTORY
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -----------------------------
# USER INPUT
# -----------------------------

user_input = st.chat_input(
    "Ask anything or paste text to explain..."
)


if user_input:

    # Show user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)


    # Generate AI answer

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                answer = st.session_state.chatbot.ask(
                    user_input
                )

                st.markdown(answer)

            except Exception as error:

                answer = (
                    "Sorry, I couldn't process your request."
                )

                st.error(str(error))


    # Save AI message

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })