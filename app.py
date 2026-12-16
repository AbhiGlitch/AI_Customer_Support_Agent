import os
import streamlit as st
import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")

st.title("AI Customer Support Agent")

st.write("Ask me about your orders, refunds, or support issues.")

if "messages" not in st.session_state:
    st.session_state.messages = []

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

        response = requests.post(
            API_URL,
            json={
                "message": user_input,
                "thread_id": "customer_101"
            }
        )

        answer = response.json()["answer"]

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()