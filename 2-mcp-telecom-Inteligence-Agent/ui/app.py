import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from client.claude_mcp_client import ClaudeMCPClient
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Telecom AI Agent", page_icon="📡", layout="centered")
st.title("📡 Telecom AI Agent")
st.caption("Powered by Claude + MCP Tools")

# Init client once
if "client" not in st.session_state:
    st.session_state.client = ClaudeMCPClient()
    st.session_state.connected = False
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Connection status
if not st.session_state.connected:
    st.warning("Not connected to MCP server.")
    if st.button("🔌 Connect to AI Agent"):
        with st.spinner("Connecting to MCP server..."):
            try:
                st.session_state.client.connect()
                st.session_state.connected = True
                st.success("✅ Connected!")
                st.rerun()
            except Exception as e:
                st.error(f"Connection failed: {e}")
else:
    st.success("✅ Connected to MCP server")

    if st.session_state.client.available_tools:
        with st.expander("🔧 Available MCP Tools"):
            for tool in st.session_state.client.available_tools:
                st.markdown(f"**{tool['name']}** — {tool['description']}")

# Chat history
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Query input
query = st.chat_input("Ask about a customer (e.g. Analyze customer 7590-VHVEG)")

if query:
    if not st.session_state.connected:
        st.warning("Please connect to the MCP server first.")
    else:
        st.session_state.chat_history.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing..."):
                try:
                    result = st.session_state.client.run_query_sync(query)
                    st.markdown(result)
                    st.session_state.chat_history.append({"role": "assistant", "content": result})
                except Exception as e:
                    st.error(f"Error: {e}")
