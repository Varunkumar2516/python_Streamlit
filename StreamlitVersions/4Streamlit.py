import streamlit as st
import pandas as pd
st.title("Simple Data Viewer")


# Upload fils
file=st.file_uploader("Upload A Csv FIle",type='csv')

if file  is not None:
    df=pd.read_csv(file)
    
    st.write("Data Preview ")
    st.dataframe(df)
    st.text(f"Size of file: {df.shape}")
    st.text(f"Information of columns {df.info()}")
    st.text(f"Mathmatical Information of columns {df.describe()}")
    st.slider('navigation')
    column = st.selectbox("Select a column to describe", df.columns)
    st.write(df[column].head())
    st.write(df[column].describe())

else:
    st.warning("Please upload a CSV file.")
