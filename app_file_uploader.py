from knowledge_base import KnowledgeBaseService  #[cite: 4]
import streamlit as st  #[cite: 4]
import config_ui as ui

# Page configuration
st.set_page_config(
    page_title=ui.PAGE_TITLE,
    page_icon=ui.PAGE_ICON,
    layout="centered",
)

# Inject custom styles
st.markdown(ui.CUSTOM_CSS, unsafe_allow_html=True)

# Main headers
st.markdown(
    "<h1 style='text-align: center;'>📖 The Constant Archive</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<div class='dst-divider'>—— ❖ Science Machine Blueprint Ingestion ❖ ——</div>",
    unsafe_allow_html=True,
)

# File uploader
file = st.file_uploader(  #[cite: 4]
    "Insert Blueprint / Knowledge Scroll (.TXT)",  #[cite: 4]
    type=["txt"],  #[cite: 4]
    accept_multiple_files=False,  #[cite: 4]
)

# Initialize service
if "service" not in st.session_state:  #[cite: 4]
    st.session_state["service"] = KnowledgeBaseService()  #[cite: 4]

if file is not None:  #[cite: 4]
    file_name = file.name  #[cite: 4]
    file_size = file.size / 1024  # KB[cite: 4]
    text = file.getvalue().decode("utf-8")  #[cite: 4]

    # Parchment display card
    preview_snippet = text[:500] + ("..." if len(text) > 500 else "")
    st.markdown(
        f"""
        <div class="parchment-card">
            <h3>📜 Discovered Scroll: {file_name}</h3>
            <p><strong>Scroll Weight:</strong> {file_size:.2f} KB | <strong>Format:</strong> Plain Text Archive</p>
            <hr style="border: 0; border-top: 1px dashed #734b27; margin: 12px 0;">
            <div style="max-height: 180px; overflow-y: auto; white-space: pre-wrap; font-size: 0.9em; line-height: 1.4;">{preview_snippet}</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

    with st.spinner(
        "⚙️ Science Machine is processing recipe blueprints..."  #[cite: 4]
    ):
        res = st.session_state["service"].upload_by_str(  #[cite: 4]
            text, file_name  #[cite: 4]
        )  #[cite: 4]

        if "Successfully" in res:
            st.success(
                f"✨ [Prototype Unlocked]: {res} (Recorded in Shadow Codex)"
            )
        else:
            st.warning(
                f"⚠️ [Duplicate Blueprint]: {res} (Already in Archive)"
            )