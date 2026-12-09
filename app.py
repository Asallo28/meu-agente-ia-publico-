import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1"
)

st.set_page_config(
    page_title="Jarvis AI",
    page_icon="🤖"
)

st.title("🤖 Jarvis AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Como posso ajudar?")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = client.chat.completions.create(
        model="meta-llama/llama-3.1-8b-instruct:free",
        messages=st.session_state.messages
    )

    resposta = response.choices[0].message.content

    st.session_state.messages.append(
        {"role": "assistant", "content": resposta}
    )

    with st.chat_message("assistant"):
        st.write(resposta)
