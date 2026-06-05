import streamlit as st

st.set_page_config(page_title="Example Page", page_icon=":sparkles:")

st.title("Example Page")
st.write(
    "This is an additional page. Files placed in the `pages/` directory "
    "are auto-discovered by Streamlit and shown in the sidebar."
)

st.info("Rename this file or add more pages to build a multi-page app.")
