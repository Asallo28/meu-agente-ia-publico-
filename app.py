import streamlit as st

st.set_page_config(
    page_title="Meu Agente IA",
    page_icon="🤖"
)

st.title("🤖 Meu Agente IA")

pergunta = st.chat_input("Digite sua mensagem")

if pergunta:
    with st.chat_message("user"):
        st.write(pergunta)

    with st.chat_message("assistant"):
        st.write(f"Você escreveu: {pergunta}")
