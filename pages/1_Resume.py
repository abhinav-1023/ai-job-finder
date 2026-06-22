import streamlit as st
import uuid
from core.database import supabase

st.title("📄 Resume Upload")

st.write("Upload your Master Resume")

uploaded_file = st.file_uploader(
    "Choose PDF",
    type=["pdf"]
)

if uploaded_file:

    if uploaded_file.size > 5 * 1024 * 1024:

        st.error("Maximum file size is 5MB")

        st.stop()

    file_name = f"{uuid.uuid4()}.pdf"

    with st.spinner("Uploading Resume..."):

        response = supabase.storage.from_("resumes").upload(
            file_name,
            uploaded_file.getvalue(),
            {"content-type": "application/pdf"}
        )

    st.success("Resume Uploaded Successfully!")

    st.write("Stored File")

    st.code(file_name)