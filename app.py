import streamlit as st
from agent import build_agent, run_query

st.set_page_config(page_title="Multi-Tool AI Agent", page_icon="🤖")
st.title("🤖 Multi-Tool AI Agent")
st.caption("Powered by Gemini, SerpAPI Search, Wikipedia, and Python Calculator")

if "agent" not in st.session_state:
  st.session_state.agent = build_agent()

if "messages" not in st.session_state:
  st.session_state.messages = []

for msg in st.session_state.messages:
  with st.chat_message(msg["role"]):
    st.markdown(msg["content"])

prompt = st.chat_input("Ask a math question, a Wikipedia fact, or live news...")
if prompt:
  st.session_state.messages.append({"role": "user", "content": prompt})
  with st.chat_message("user"):
    st.markdown(prompt)

  with st.chat_message("assistant"):
    with st.spinner("Thinking..."):
      answer = run_query(st.session_state.agent, prompt)
    st.markdown(answer)

  st.session_state.messages.append({"role": "assistant", "content": answer})