# Shared page setup and HTML pieces for the UI. Styles live in static/style.css.

from html import escape
from pathlib import Path

import streamlit as st

# Real deterministic guards are wired in guard.py and applied in app.py
# (input + output). Checks are active.
CHECKS_READY = True

STATIC = Path(__file__).parent / "static"


def load_css():
    st.html(STATIC / "style.css")


def run_ui():
    """Page setup and navigation, shared by app.py and ui.py."""
    st.set_page_config(page_title="PromptGuard", page_icon=str(STATIC / "icon.svg"), layout="wide")
    load_css()
    st.logo(str(STATIC / "logo.svg"), size="large")
    pages = [
        st.Page("views/home.py", title="Home", default=True),
        st.Page("views/chat.py", title="Live demo", url_path="demo"),
    ]
    st.navigation(pages, position="top").run()


def message_html(role, text, status="ok", trace=(), new=False):
    """One chat message. Text is escaped, so model output is never run as HTML or Markdown."""
    steps = "".join(f'<span class="{state}">{escape(label)}</span>' for label, state in trace)
    return (
        f'<div class="pg-row {role}{" new" if new else ""}">'
        f'<div class="pg-bubble {status}">{escape(text)}</div>'
        f'{f"<div class=pg-trace>{steps}</div>" if steps else ""}</div>'
    )


def header_html(state, label):
    return (
        '<div class="pg-head"><div class="pg-title">Shop assistant</div>'
        f'<div class="pg-badge {state}">{escape(label)}</div></div>'
    )


def macbook_html(*messages):
    """A MacBook showing the demo, built from the same pieces the real chat page uses."""
    return (
        '<div class="pg-mac"><div class="pg-lid"><div class="pg-screen">'
        f'{header_html("ok", "Guard on")}<div class="pg-talk">{"".join(messages)}</div>'
        '<div class="pg-field">Ask the shop assistant<i></i></div>'
        '</div></div><div class="pg-base"></div></div>'
    )


TYPING = '<div class="pg-row"><div class="pg-typing" role="status" aria-label="Thinking"><i></i><i></i><i></i></div></div>'
