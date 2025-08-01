import streamlit as st

st.set_page_config(layout="wide")
st.title("🎛️ Streamlit Widgets Playground")

# 1. Button
if st.button("Click me"):
    st.write("🎉 You clicked the button!")

# 2. Slider
age = st.slider("Select your age", 0, 100, 25)
st.write("Your age is:", age)

# 3. Text Input
name = st.text_input("Enter your name")
if name:
    st.write(f"Hello, {name}!")

# 4. Number Input
num = st.number_input("Pick a number", min_value=0, max_value=10, step=1)
st.write("Number is:", num)

# 5. Selectbox (Dropdown)
color = st.selectbox("Pick a color", ["Red", "Green", "Blue"])
st.write("You selected:", color)

# 6. Multiselect
fruits = st.multiselect("Choose fruits", ["Apple", "Banana", "Mango", "Grapes"])
st.write("You selected:", fruits)

# 7. Checkbox
agree = st.checkbox("I agree to the terms")
if agree:
    st.write("✅ Thanks for agreeing!")

# 8. Radio Buttons
gender = st.radio("Select Gender", ["Male", "Female", "Other"])
st.write("You chose:", gender)

# 9. File Uploader
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded_file:
    import pandas as pd
    df = pd.read_csv(uploaded_file)
    st.write("📄 Uploaded Data:")
    st.dataframe(df)
