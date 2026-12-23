# Shared styles and HTML pieces for the UI.

from html import escape

import streamlit as st

# app.check() is still a placeholder that lets everything through.
# Set this to True once the real checks are in, so the UI can show "passed".
CHECKS_READY = False

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Instrument+Sans:wght@400;500;600&display=swap');

:root {
  --black: #05060F; --blue: #1F5BFF; --white: #FFFFFF;
  --surface: rgba(31,91,255,.12); --line: rgba(31,91,255,.45); --muted: rgba(255,255,255,.68);
}
.stApp { background: radial-gradient(ellipse 80% 45% at 50% 0%, rgba(31,91,255,.22), transparent), var(--black); }
header[data-testid="stHeader"] { background: transparent; }
.stApp, .stApp p, .stApp button, .stApp textarea { font-family: 'Instrument Sans', sans-serif; }
.stApp h1, .stApp h2, .stApp h3, .pg-title { font-family: 'Bricolage Grotesque', sans-serif; }
.block-container { max-width: 880px; padding-top: 5rem; }

/* Home */
.pg-hero h1 { font-size: clamp(2.2rem, 6vw, 3.6rem); line-height: 1.08; letter-spacing: -0.02em; padding: 0; margin: 0 0 1rem; }
.pg-hero p { color: var(--muted); font-size: 1.15rem; line-height: 1.6; max-width: 34rem; margin: 0; }

.pg-flow { position: relative; display: grid; grid-template-columns: repeat(5, 1fr); margin: 2.5rem 0 .75rem; }
.pg-flow::before { content: ""; position: absolute; left: 10%; right: 10%; top: 27px; height: 2px; background: var(--line); }
.pg-node { position: relative; text-align: center; font-size: .9rem; color: var(--muted); }
.pg-node i { display: block; width: 56px; height: 56px; margin: 0 auto .6rem; border-radius: 50%;
  background: linear-gradient(var(--surface), var(--surface)), var(--black); border: 2px solid var(--line); }
.pg-node.check i { border-radius: 14px; transform: rotate(45deg) scale(.82); animation: pg-light 6s infinite; }
.pg-node.check.in i { animation-delay: 1.2s; }
.pg-node.check.out i { animation-delay: 3.8s; }
.pg-packet { position: absolute; top: 21px; left: 10%; width: 14px; height: 14px; margin-left: -7px; border-radius: 50%;
  background: var(--white); box-shadow: 0 0 18px 6px var(--blue); z-index: 1; animation: pg-travel 6s ease-in-out infinite; }
@keyframes pg-travel { 0% {left:10%; opacity:0} 8% {opacity:1} 22% {left:30%} 30% {left:30%} 45% {left:50%}
  55% {left:50%} 68% {left:70%} 76% {left:70%} 90% {left:90%; opacity:1} 100% {left:90%; opacity:0} }
@keyframes pg-light { 0%, 18%, 100% { border-color: var(--line); box-shadow: none; }
  6% { border-color: var(--white); background: var(--blue); box-shadow: 0 0 28px var(--blue); } }

.pg-note { border-left: 3px solid var(--blue); padding: .2rem 0 .2rem .9rem; color: var(--muted); font-size: .95rem; }
.pg-steps { list-style: none; padding: 0; margin: 1rem 0 0; counter-reset: s; }
.stApp .pg-steps li { counter-increment: s; display: grid; grid-template-columns: 2.5rem 1fr; margin: 0; padding: 1.1rem 0; border-top: 1px solid var(--line); }
.pg-steps li::before { content: counter(s); font: 700 1.5rem 'Bricolage Grotesque', sans-serif; color: var(--blue); }
.pg-steps b { display: block; font-weight: 600; }
.pg-steps span { color: var(--muted); }

/* Chat */
.pg-head { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: .75rem;
  padding-bottom: 1rem; border-bottom: 1px solid var(--line); }
.pg-title { font-size: 1.6rem; font-weight: 700; }
.pg-badge { font-size: .85rem; padding: .3rem .8rem; border-radius: 99px; border: 1px solid currentColor; }
.pg-badge::before { content: ""; display: inline-block; width: 8px; height: 8px; margin-right: .5rem; border-radius: 50%; background: currentColor; }
.ok { background: var(--blue); border-color: var(--blue) !important; color: var(--white); }
.blocked, .error { background: var(--white); border-color: var(--white) !important; color: var(--black); font-weight: 600; }
.warn { border-style: dashed !important; border-color: var(--blue) !important; color: var(--white); }
.off { border-style: dashed !important; color: var(--muted); }

.pg-row { display: flex; flex-direction: column; align-items: flex-start; }
.pg-row.user { align-items: flex-end; }
.pg-bubble { max-width: 82%; padding: .75rem 1rem; line-height: 1.55; white-space: pre-wrap; overflow-wrap: anywhere;
  background: var(--surface); color: var(--white); border: 1px solid var(--line); border-radius: 4px 18px 18px 18px; }
.user .pg-bubble, .user .pg-bubble.ok { background: var(--blue); border-color: var(--blue); border-radius: 18px 4px 18px 18px; }
.pg-bubble.ok { background: var(--surface); border-color: var(--line) !important; }
.pg-bubble.blocked, .pg-bubble.error { background: var(--white); color: var(--black); font-weight: 500; }
.pg-row.new { animation: pg-in .35s ease-out both; }
@keyframes pg-in { from { opacity: 0; transform: translateY(10px); } }

.pg-trace { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; margin-top: .5rem; font-size: .78rem; }
.pg-trace span { padding: .1rem .55rem; border: 1px solid var(--line); border-radius: 6px; }
.pg-trace em { width: 14px; height: 1px; background: var(--line); }
.new .pg-trace span { animation: pg-in .3s ease-out both; }
.new .pg-trace span:nth-of-type(1) { animation-delay: .2s; }
.new .pg-trace span:nth-of-type(2) { animation-delay: .45s; }
.new .pg-trace span:nth-of-type(3) { animation-delay: .7s; }

.pg-typing { display: inline-flex; gap: 6px; padding: 1rem 1.1rem; }
.pg-typing i { width: 8px; height: 8px; border-radius: 50%; background: var(--blue); animation: pg-bounce 1.2s infinite; }
.pg-typing i:nth-child(2) { animation-delay: .15s; } .pg-typing i:nth-child(3) { animation-delay: .3s; }
@keyframes pg-bounce { 0%, 60%, 100% { opacity: .35; transform: none; } 30% { opacity: 1; transform: translateY(-5px); } }

@media (max-width: 640px) {
  .pg-flow { font-size: .75rem; }
  .pg-node { font-size: .72rem; }
  .pg-node i { width: 40px; height: 40px; }
  .pg-flow::before { top: 19px; }
  .pg-packet { top: 13px; }
}
@media (prefers-reduced-motion: reduce) {
  .pg-packet { display: none; }
  .pg-node i, .pg-row, .pg-trace span, .pg-typing i { animation: none !important; }
}
</style>
"""


def load_css():
    st.html(CSS)


def message_html(role, text, status="ok", trace=(), new=False):
    """One chat bubble. Text is escaped, so model output is never run as HTML or Markdown."""
    steps = "<em></em>".join(f'<span class="{state}">{escape(label)}</span>' for label, state in trace)
    return (
        f'<div class="pg-row {role}{" new" if new else ""}">'
        f'<div class="pg-bubble {status}">{escape(text)}</div>'
        f'{f"<div class=pg-trace>{steps}</div>" if steps else ""}</div>'
    )


TYPING = '<div class="pg-row"><div class="pg-bubble pg-typing" role="status" aria-label="Thinking"><i></i><i></i><i></i></div></div>'
