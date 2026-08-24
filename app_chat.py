import os
from history_stores import HistoryStoreService
from rag import RagService
import streamlit as st
import config_ui as ui

# Page configuration
st.set_page_config(
    page_title=ui.PAGE_TITLE,
    page_icon=ui.PAGE_ICON,
    layout="centered",
)

# Inject custom CSS
st.markdown(ui.CUSTOM_CSS, unsafe_allow_html=True)

# Main headers
st.markdown(
    "<h1 style='text-align: center;'>🕯️ Maxwell's Survival Oracle</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<div class='dst-divider'>—— ❖ Don't Starve Knowledge & Crafting Codex ❖ ——</div>",
    unsafe_allow_html=True,
)

# Initialize Backend Services in Session State
if "rag_app" not in st.session_state:
    rag_service = RagService()
    history_service = HistoryStoreService(db_path="./data/chat_history.db")
    st.session_state["history_service"] = history_service
    st.session_state["rag_app"] = history_service.wrap_rag_chain(
        rag_service.chain
    )

# Sidebar: Session / Survivor Management
with st.sidebar:
    st.markdown("### 👤 Survivor Codex")
    session_id = st.text_input("Survivor Session ID", value="survivor_wilson")

    if st.button("🧹 Clear Session Screen"):
        st.session_state["messages"] = []
        st.rerun()

# Maintain local UI message history per session
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display conversation history
for msg in st.session_state["messages"]:
    avatar = "👤" if msg["role"] == "user" else "🎩"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])

# User Input
if prompt := st.chat_input("Ask about crafting recipes, bosses, or seasons..."):
    # 1. Render User Message
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.write(prompt)

    # 2. Invoke RAG + History Service
    with st.chat_message("assistant", avatar="🎩"):
        with st.spinner("Consulting the Dark Codex..."):
            history_service = st.session_state["history_service"]
            app = st.session_state["rag_app"]

            response = history_service.invoke_with_history(
                app, prompt, session_id
            )
            st.write(response)

    # 3. Store AI Message
    st.session_state["messages"].append(
        {"role": "assistant", "content": response}
    )