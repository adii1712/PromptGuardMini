# UI entry point: streamlit run ui.py

import streamlit as st

from theme import load_css

st.set_page_config(page_title="PromptGuard", page_icon="🛡️", layout="centered")
load_css()

pages = [
    st.Page("views/home.py", title="Home", default=True),
    st.Page("views/chat.py", title="Live demo", url_path="demo"),
]
st.navigation(pages, position="top").run()
