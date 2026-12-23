# Ui File

import streamlit as st
from app import chat

st.title("🛡️ ModelArmor demo")
guard_on = st.sidebar.toggle("Guard on", value=True)

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).text(text)

if message := st.chat_input("Ask something"):
    st.chat_message("user").text(message)
    with st.spinner("Thinking..."):
        reply = chat(message, guard_on)
    st.chat_message("assistant").text(reply)
    st.session_state.history += [("user", message), ("assistant", reply)]
    
