import streamlit as st

st.set_page_config(
    page_title="AI Job Finder",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Job Finder")

st.write("Welcome Abhinav!")

st.info("Your AI Career Assistant")

col1, col2, col3 = st.columns(3)

col1.metric("Jobs Found", "0")
col2.metric("Matched", "0")
col3.metric("Applied", "0")

st.divider()

st.subheader("Today's Activity")

st.write("No jobs scanned yet.")