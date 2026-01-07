import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(page_title="My Streamlit App", layout="centered")

# Title
st.title("Streamlit Deployment Demo")

# Sidebar
st.sidebar.header("Controls")

name = st.sidebar.text_input("Enter your name", "Guest")
number = st.sidebar.slider("Pick a number", 1, 100, 50)

# Main content
st.write(f"👋 Hello, **{name}**!")
st.write(f"🔢 You selected the number **{number}**")

# Example dataframe
st.subheader("Sample DataFrame")
df = pd.DataFrame({
    "A": np.random.randn(10),
    "B": np.random.randn(10)
})
st.dataframe(df)

# Plot example
st.subheader("Line Chart Example")
st.line_chart(df)

st.success("App is running successfully 🎉")
