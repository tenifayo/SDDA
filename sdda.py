import streamlit as st
import pandas as pd
import base64
from pathlib import Path
from loguru import logger

from agents.workflow import main_agent, llm




#  Streamlit Page Configuration
st.set_page_config(page_title="Self-Debugging Data Analyst 🤖📊", layout="wide")

st.title("🧠 Self-Debugging Data Analyst Agent")
st.caption("Upload your dataset and ask analytical questions in natural language.")



def save_uploaded_file(uploaded_file):
    """
    Saves uploaded Streamlit file to /data/uploads/ and returns its path.
    """
    uploads_dir = Path("data/uploads")
    uploads_dir.mkdir(parents=True, exist_ok=True)
    file_path = uploads_dir / uploaded_file.name
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return str(file_path)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Upload Section

uploaded_file = st.file_uploader(
    "Upload your dataset (.csv or .xlsx)",
    type=["csv", "xlsx"],
    help="The agent will analyze this file automatically.",
)

if uploaded_file:
    file_path = save_uploaded_file(uploaded_file)
    st.session_state["data_path"] = file_path
    st.success(f"✅ File uploaded: {uploaded_file.name}")


for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


prompt = st.chat_input("Ask a question about your data...")
if prompt:
    if "data_path" not in st.session_state:
        st.warning("Please upload a dataset before asking a question.")
        st.stop()

    # Display user message in chat
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.chat_history.append({"role": "user", "content": prompt})

    # ---- Run the LangGraph Agent ----
    with st.chat_message("assistant"):
        st.markdown("⏳ Thinking...")

        try:
            # Initial state passed to agent
            state = {
                "task": prompt,
                "llm": llm,  
                "data_path": st.session_state["data_path"],
                "code": None,
                "output": None,
                "error": None,
                "image": None,
                "column_names": None
            }

            result = main_agent.invoke(state)

            # Display final result
            if "final_answer" in result:
                st.markdown(result['final_answer'])

            # If output or plot exists
            # if result.get("output"):
            #     with st.expander("Raw Output"):
            #         st.code(result["output"])

            if result.get("image"):
                img_bytes = base64.b64decode(result["image"])
                st.image(img_bytes, caption="Generated Plot")

            # Append to chat
            st.session_state.chat_history.append(
                {"role": "assistant", "content": result.get("final_answer", "No answer.")}
            )

        except Exception as e:
            st.error(f"⚠️ Agent failed: {e}")
            logger.exception(e)


