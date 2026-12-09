import streamlit as st
import google.generativeai as genai

# Configura Gemini
genai.configure(
    api_key=st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel("gemini-3.8-flash-lite")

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
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    try:
        resposta = model.generate_content(prompt)

        texto = resposta.text

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": texto
            }
        )

        with st.chat_message("assistant"):
            st.write(texto)

    except Exception as e:
        st.error(str(e))
