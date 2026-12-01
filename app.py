import streamlit as st

st.set_page_config(
    page_title="Smart Resume Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Smart Resume Assistant")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

job_role = st.text_input("Target Job Role")

if uploaded_file:
    st.success("Resume uploaded successfully!")

if st.button("Analyze Resume"):
    st.info("Resume analysis started...")