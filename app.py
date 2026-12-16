
import os
import uuid
import streamlit as st
import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")

st.title("AI Customer Support Agent")

st.write("Ask me about your orders, refunds, or support issues.")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("How can I help you?")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner("Thinking..."):

        try:
            response = requests.post(
                API_URL,
                json={
                    "message": user_input,
                    "thread_id": st.session_state.thread_id
                },
                timeout=60
            )

            if response.status_code == 200:
                try:
                    answer = response.json()["answer"]
                except ValueError:
                    answer = f"Invalid response: {response.text[:500]}"
            else:
                answer = f"Backend error ({response.status_code}): {response.text[:500]}"

        except requests.exceptions.RequestException as e:
            answer = f"Could not connect to backend: {e}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
