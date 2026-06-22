import streamlit as st
import os

st.title("📄 Resume")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    os.makedirs("resume", exist_ok=True)

    save_path = os.path.join("resume", "master_resume.pdf")

    with open(save_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("Resume uploaded successfully!")

    st.write("Saved as:")

    st.code(save_path)