import streamlit as st
import google.generativeai as genai

# Configuração da página
st.set_page_config(
    page_title="Jarvis AI",
    page_icon="🤖",
    layout="centered"
)

# Configuração Gemini
genai.configure(
    api_key=st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel(
    "gemini-3.8-flash"
)

# Sidebar
with st.sidebar:

    st.title("🤖 Jarvis")

    st.write("Assistente pessoal com Gemini")

    if st.button("🗑️ Nova conversa"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    if "messages" in st.session_state:
        st.write(
            f"Mensagens: {len(st.session_state.messages)}"
        )

# Inicialização do histórico
if "messages" not in st.session_state:
    st.session_state.messages = []

# Título principal
st.title("🤖 Jarvis AI")

st.caption("Powered by Google Gemini")

# Exibe mensagens
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrada do usuário
prompt = st.chat_input(
    "Digite sua mensagem..."
)

if prompt:

    # Salva mensagem do usuário
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Pensando..."):

            try:

                # Usa apenas as últimas mensagens
                historico = st.session_state.messages[-10:]

                contexto = "\n".join([
                    f"{m['role']}: {m['content']}"
                    for m in historico
                ])

                resposta = model.generate_content(
                    contexto
                )

                texto = resposta.text

            except Exception as e:

                texto = (
                    "Ocorreu um erro.\n\n"
                    f"Detalhes: {str(e)}"
                )

        st.markdown(texto)

    # Salva resposta
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": texto
        }
    )
