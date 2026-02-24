from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src.config import load_config


st.set_page_config(
    page_title="Sales Agent",
    page_icon=":telephone_receiver:",
)

project_env_path = Path(__file__).resolve().parent / ".env"
config = load_config(env_path=project_env_path)

st.title("Sales Agent")
st.write("Click the button to open your ElevenLabs sales agent.")

if not config.agent_id:
    st.error("AGENT_ID not found.")
    st.write(f"Expected `.env` at: `{project_env_path}`")
    st.code("AGENT_ID=your_elevenlabs_agent_id")
    st.caption("On Windows, make sure the file name is exactly `.env` and not `.env.txt`.")
    st.stop()

if "show_agent" not in st.session_state:
    st.session_state.show_agent = False

col_open, col_hide = st.columns(2)

with col_open:
    if st.button("Open Agent", type="primary", use_container_width=True):
        st.session_state.show_agent = True

with col_hide:
    if st.button("Hide Agent", use_container_width=True):
        st.session_state.show_agent = False

if st.session_state.show_agent:
    widget_html = f"""
    <div style="padding: 8px 0;">
      <elevenlabs-convai agent-id="{config.agent_id}"></elevenlabs-convai>
    </div>
    <script src="https://elevenlabs.io/convai-widget/index.js" async type="text/javascript"></script>
    """
    components.html(widget_html, height=560, scrolling=False)
else:
    st.info("Press 'Open Agent' to start conversation.")
