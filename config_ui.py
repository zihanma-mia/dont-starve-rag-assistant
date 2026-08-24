"""UI configurations, styles, and themes for Don't Starve knowledge base."""

PAGE_TITLE = "The Constant Archive - Don't Starve Assistant"
PAGE_ICON = "🕯️"

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=MedievalSharp&family=Special+Elite&display=swap');

/* 1. 全局背景与字体 */
html, body, [data-testid="stAppViewContainer"], .stApp {
    background-color: #241911 !important;
    background-image: radial-gradient(#3a2718 1px, #1a120a 1px) !important;
    background-size: 20px 20px !important;
    color: #d19a4c !important;
    font-family: 'Special Elite', monospace, serif !important;
}

/* 2. 顶部导航栏 */
header[data-testid="stHeader"] {
    background-color: rgba(36, 25, 17, 0.95) !important;
    border-bottom: 1px solid #4a321d !important;
}

/* 3. 底部悬浮输入外层容器 */
[data-testid="stBottom"], [data-testid="stBottom"] > div {
    background-color: #241911 !important;
    background-image: radial-gradient(#3a2718 1px, #1a120a 1px) !important;
}

/* 4. 标题与装饰 */
h1, h2, h3 {
    font-family: 'MedievalSharp', cursive, serif !important;
    color: #d19a4c !important;
    text-shadow: 2px 2px 0px #000000;
    letter-spacing: 1px;
}

.dst-divider {
    text-align: center;
    margin: 5px 0 25px 0;
    color: #8c5d31;
    font-size: 16px;
}

/* 5. 羊皮纸对话气泡 */
[data-testid="stChatMessage"] {
    background: #ede1c7 !important;
    background-image: linear-gradient(to bottom, rgba(255,255,255,0.15), rgba(0,0,0,0.05)) !important;
    border: 2px solid #4a321d !important;
    border-radius: 6px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.6), inset 0 0 20px rgba(115, 75, 39, 0.25) !important;
    margin-bottom: 12px !important;
}

[data-testid="stChatMessage"] * {
    color: #2b1d0c !important;
    font-family: 'Special Elite', monospace !important;
}

/* 6. 底部聊天输入框：彻底穿透去白，纯米白/羊皮纸底色 */
[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] > div > div,
[data-testid="stChatInput"] textarea,
.stChatInputContainer,
.stChatInputContainer > div {
    background: #ede1c7 !important;
    background-color: #ede1c7 !important;
    border-color: #4a321d !important;
    box-shadow: none !important;
}

/* 外边框统一 */
[data-testid="stChatInput"] {
    border: 2px solid #4a321d !important;
    border-radius: 8px !important;
    overflow: hidden !important;
}

/* 输入框内部文字与光标：深炭木褐色 */
[data-testid="stChatInput"] textarea {
    color: #2b1d0c !important;
    font-family: 'Special Elite', monospace !important;
    font-size: 1rem !important;
    font-weight: bold !important;
    caret-color: #2b1d0c !important;
}

/* 占位提示文字 */
[data-testid="stChatInput"] textarea::placeholder {
    color: #734b27 !important;
    opacity: 0.85 !important;
}

/* 发送箭头按钮与容器 */
[data-testid="stChatInput"] button {
    background-color: transparent !important;
    border: none !important;
}

[data-testid="stChatInput"] button svg {
    fill: #4a321d !important;
}

[data-testid="stChatInput"] button:hover svg {
    fill: #1a120a !important;
}

/* 7. 侧边栏精准样式（排除图标字体） */
[data-testid="stSidebar"] {
    background-color: #1a120a !important;
    border-right: 2px solid #4a321d !important;
}

/* 仅针对文字、标题、标签应用自定义字体，不破坏系统图标 */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span:not([data-testid="stIconMaterial"]),
[data-testid="stSidebar"] label {
    color: #d19a4c !important;
    font-family: 'MedievalSharp', cursive !important;
}

/* 确保侧边栏折叠按钮的图标恢复正常渲染 */
[data-testid="stSidebarCollapseButton"] button {
    color: #d19a4c !important;
}
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapseButton"] span {
    font-family: inherit !important;
}

/* 侧边栏输入框 */
[data-testid="stSidebar"] input {
    background-color: #241911 !important;
    color: #d19a4c !important;
    border: 1px solid #8c5d31 !important;
    font-family: 'Special Elite', monospace !important;
}

/* 侧边栏按钮 */
[data-testid="stSidebar"] .stButton > button {
    background-color: #2b1d0c !important;
    color: #d19a4c !important;
    border: 1.5px solid #d19a4c !important;
    font-family: 'MedievalSharp', cursive !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.5);
}

[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #3d2812 !important;
    border-color: #f1b358 !important;
    color: #ffffff !important;
}
</style>
"""