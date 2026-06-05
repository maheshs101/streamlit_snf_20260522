import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Streamlit Starter",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Streamlit Starter App")
st.caption("A minimal starting point. Edit `app.py` to begin building.")

with st.sidebar:
    st.header("Controls")
    name = st.text_input("Your name", value="World")
    n_rows = st.slider("Rows of sample data", min_value=5, max_value=100, value=20)
    show_chart = st.checkbox("Show chart", value=True)

st.subheader(f"Hello, {name}!")

df = pd.DataFrame(
    np.random.randn(n_rows, 3),
    columns=["A", "B", "C"],
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("**Sample data**")
    st.dataframe(df, use_container_width=True)

with col2:
    st.markdown("**Summary**")
    st.dataframe(df.describe(), use_container_width=True)

if show_chart:
    st.markdown("---")
    st.subheader("Line chart")
    st.line_chart(df)
