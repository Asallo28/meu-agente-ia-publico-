import streamlit as st
import google.generativeai as genai

# Configuração
genai.configure(
    api_key=st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel(
    "gemini-3.8-flash"
)

# Página
st.set_page_config(
    page_title="Jarvis AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Jarvis AI")

# Histórico limitado
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe somente as últimas 20 mensagens
for msg in st.session_state.messages[-20:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrada
prompt = st.chat_input("Digite sua mensagem...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Pensando..."):

            try:

                resposta = model.generate_content(
                    prompt,
                    generation_config={
                        "temperature": 0.6,
                        "max_output_tokens": 300
                    }
                )

                texto = resposta.text

            except Exception as e:

                texto = f"Erro: {e}"

        st.markdown(texto)

    st.session_state.messages.append({
        "role": "assistant",
        "content": texto
    })
