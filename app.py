# app.py
# import streamlit as st
# import pandas as pd

# # from agents.file_manager import  load_file

# st.set_page_config(page_title="Data Preprocessing App", layout="wide")

# st.title("📂 Data Upload & Preview")

# # Create upload directory if it doesn't exist
# # UPLOAD_DIR = "uploads"
# # os.makedirs(UPLOAD_DIR, exist_ok=True)

# # Sidebar - file upload
# st.sidebar.header("Upload CSV Files")
# uploaded_file = st.sidebar.file_uploader("Choose CSV files", type="csv", accept_multiple_files=False)

# if uploaded_file is not None:
#     try:
#         # Read CSV file
#         df = pd.read_csv(uploaded_file)
        
#         # Display success message
#         st.success("File successfully uploaded!")
        
#         # Show file info
#         st.subheader("File Information")
#         col1, col2, col3 = st.columns(3)
#         with col1:
#             st.metric("Rows", df.shape[0])
#         with col2:
#             st.metric("Columns", df.shape[1])
#         with col3:
#             st.metric("File Size", f"{uploaded_file.size / 1024:.2f} KB")
        
#         # Display dataframe preview
#         st.subheader("Data Preview")
#         st.dataframe(df)
        
#         # Show basic statistics
#         st.subheader("Basic Statistics")
#         st.write(df.describe())
        
#     except Exception as e:
#         st.error(f"Error reading file: {e}")
# else:
#     st.info("Please upload a CSV file to get started.")


import streamlit as st
import pandas as pd
from analysis_page import show_analysis_page

# Set page configuration
st.set_page_config(page_title="CSV File Preview", page_icon="📊")

# Initialize session state for page navigation and data
if 'current_page' not in st.session_state:
    st.session_state.current_page = "upload"
if 'df' not in st.session_state:
    st.session_state.df = None
if 'uploaded_file' not in st.session_state:
    st.session_state.uploaded_file = None

# Function to navigate to analysis page
def go_to_analysis():
    st.session_state.current_page = "analysis"

# Function to go back to upload page
def go_to_upload():
    st.session_state.current_page = "upload"

# Upload Page
if st.session_state.current_page == "upload":
    # App title
    st.title("📊 CSV File Upload & Preview")

    # Check if we already have data in session state
    if st.session_state.df is not None:
        # st.success("✅ Data loaded from session! You can upload a new file or continue with the current data.")
        
        df = st.session_state.df
        uploaded_file = st.session_state.uploaded_file
        
        # Show file info
        st.subheader("File Information")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Rows", df.shape[0])
        with col2:
            st.metric("Columns", df.shape[1])
        with col3:
            file_size = uploaded_file.size if uploaded_file else "N/A"
            st.metric("File Size", f"{file_size / 1024:.2f} KB" if uploaded_file else "N/A")
        
        # Display dataframe preview
        st.subheader("Data Preview")
        st.dataframe(df, hide_index=True)
        
        # Show basic statistics
        st.subheader("Basic Statistics")
        st.write(df.describe())
        
        # Analyze button
        st.markdown("---")
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("📈 Analyze Data", type="primary", use_container_width=True):
                go_to_analysis()
        with col2:
            if st.button("🔄 Clear Data", use_container_width=True):
                st.session_state.df = None
                st.session_state.uploaded_file = None
                st.rerun()
    
    # File uploader (always show)
    st.markdown("---")
    st.subheader("Upload New CSV File")
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv", key="file_uploader")

    if uploaded_file is not None:
        try:
            # Read CSV file and store in session state
            df = pd.read_csv(uploaded_file)
            st.session_state.df = df
            st.session_state.uploaded_file = uploaded_file
            st.rerun()  # Refresh to show the data immediately
            
        except Exception as e:
            st.error(f"Error reading file: {e}")
    elif st.session_state.df is None:
        st.info("Please upload a CSV file to get started.")

# Analysis Page
elif st.session_state.current_page == "analysis":
    show_analysis_page(go_to_upload)

# Add some custom CSS for better styling
st.markdown("""
<style>
    .stButton button {
        width: 100%;
    }
    .main .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)