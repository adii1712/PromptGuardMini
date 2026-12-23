import streamlit as st

from theme import CHECKS_READY

st.html("""
<div class="pg-hero">
  <h1>A checkpoint on both sides of your chatbot</h1>
  <p>PromptGuard is designed to read each message before it reaches the model,
  and each reply before it reaches the person asking.</p>
</div>
""")

if st.button("Open the live demo", type="primary"):
    st.switch_page("views/chat.py")

st.html("""
<div class="pg-flow" role="img" aria-label="A message goes from you, through the input check, to the model, through the output check, and back as a reply">
  <b class="pg-packet"></b>
  <div class="pg-node"><i></i>You</div>
  <div class="pg-node check in"><i></i>Input check</div>
  <div class="pg-node"><i></i>Model</div>
  <div class="pg-node check out"><i></i>Output check</div>
  <div class="pg-node"><i></i>Reply</div>
</div>
""")

if not CHECKS_READY:
    st.html('<p class="pg-note">Work in progress: the two checks are placeholders and currently let every message through.</p>')

st.subheader("How it works")
st.html("""
<ol class="pg-steps">
  <li><div><b>Your message is checked</b><span>Attempts to trick the assistant are meant to stop here, before the model sees them.</span></div></li>
  <li><div><b>The model answers</b><span>A small shop assistant running locally. It holds made-up customer details that it shouldn't hand out.</span></div></li>
  <li><div><b>The reply is checked</b><span>If private details slip into an answer, this is where they are meant to be caught.</span></div></li>
</ol>
""")
