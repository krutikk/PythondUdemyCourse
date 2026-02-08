import streamlit as st
st.title("Widgets in Streamlit")
st.header("Button Widget")
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")

if st.button("Click Me"):
    st.write("Button Clicked!")
value = st.slider("Select a number", 0, 100, 50)
st.write(f"You selected: {value}")
st.checkbox("I agree to the terms and conditions")
st.selectbox("Choose a color", ["Red", "Green", "Blue"])
values = st.multiselect("Select your favorite fruits", ["Apple", "Banana", "Cherry", "Date"])
st.write(f"You selected: {values}")
st.text_area("Enter your feedback")
file = st.file_uploader("Upload a file")
st.write("file uploaded: ", file.name if file else "No file uploaded")
