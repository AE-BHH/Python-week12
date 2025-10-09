import streamlit as st

st.title("My first Streamlit App")

st.header("SECTION 1")

st.subheader("Header")

st.subheader("Subheader")

st.text("Unformatted Text")

st.markdown("**Bold** and *italic* text")

st.write("AUTOMATIC DATA DISPLAY")

st.code("print('Hello, World!')", language="python")

st.latex(r"\int_{a}^{b} x^2 dx")


st.header("SECTION 2")

name = st.text_input("Enter your name", "Mary Smith")

description = st.text_area("Description", "Type something")

age = st.number_input("Age", min_value=0, max_value=120, value=30)

score = st.slider("Score", 0, 100, 50)

option = st.selectbox("Choose an option", ["Groop A", "Group B", "Group C"])

options = st.multiselect("Multiple Options", ["Red", "Green", "Blue"])

date = st.date_input("Select Date")

time = st.time_input("Select Time")

if st.button("Click Me"):
    st.write("Clicked")


if st.checkbox("Show/Hide"):
    st.write("Visible Content")


st.header("SECTION 3")

col1, col2 = st.columns(2)

with col1:
    st.header("Column 1")
    st.write("Content for column 1")


with col2:
    st.header("Column 2")
    st.write("Content for column 2")

with st.expander("Click to expand"):
    st.write("Expanded content here...")

st.sidebar.title("Sidebar")
sidebar_options = st.sidebar.selectbox("Select option", ["A", "B", "C"])
