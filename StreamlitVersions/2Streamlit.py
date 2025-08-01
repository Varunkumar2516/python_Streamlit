import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(layout="wide")
"""1 .Simple Text Utility Functions"""
# 1.title() main title ofpage
st.title(" Streamlit FUnctions ")

#2  header() for Sections heading
st.header("Section 1")
#subheadings
st.subheader("Functions :\n1. st.title() \n2. st.header() and st.subheader() \n3. st.text() \n4. st.markdown() \n5. st.write() \n6. st.code() \n7.latex() ")

# 3markdown() for differnent ways to express the text
st.markdown("# __markdown with bold and big font size__")

#4 write() This one is smart — it detects the type and displays it correctly. You can use it for anything.
st.write("Hell0")


# 5 code() to print the Code to our page
st.code("""
import streamlit as st
        st.title("hello")""")

# 6 latex() to print the mathmaticals symbols like (Derivative ,integration,etc)

st.latex("x^2 +y2 +6=0")



"""2. Display Functions(Displaying Data in Streamlit)"""
# 
p=np.random.randint(50,100,size=100)
cgpa=p/10
x=pd.DataFrame({"Marks":p,
             "Cgpa":cgpa})

"1. dataframe"
st.dataframe(x)


"2. Metrics"
st.metric('Revenue','Rs 3L','3%')

" 3. table()"
st.table(x.head())

" 4. json()"
st.json({"Marks":p,
             "Cgpa":cgpa})

"""Sidebar in Streamlit"""
# Show text in the sidebar
st.sidebar.title("Navigation")

choice = st.sidebar.selectbox("Choose option", ["A", "B", "C"])
st.write(f"You selected: {choice}")



"Display the Images and video"

st.image("image.jpeg")
"Similarly for Videos and Audio"


" Streamlit Layout Tools:Streamlit gives us control over layout so we can arrange content side-by-side, in columns, or even in the sidebar."
"1.1. st.columns() → Place things side-by-side"
col1,col2=st.columns(2)

with col1:
    st.header("Left side")
    st.dataframe(x.head())
with col2:
    st.header("Right side")
    # st.line_chart(x['Cgpa'].sort_values(ascending=False).plot())

with st.expander(" View Raw Data"):
    st.table(x)


"""For showing the information to user about work(Status Showing)"""
st.error("Login Failed")
st.success("Login Successfull")
st.info("Login Information")
st.warning("Login failed")


import time
"progress bar"
progressbar=st.progress(0)
for i in range(1,101):
    time.sleep(0)
    progressbar.progress(i)





"Taking user INput "
"Text Input :"
"Number input"
""
name=st.text_input("Enter name")
number=st.number_input("Enter age")
date=st.date_input("Enter Date of Birth")
file=st.file_uploader("Enter csv file",type=["csv",'ipynb','py'])

#button
button=st.button("Submit")

if button:
    st.write(f"Your name: {name}")
    st.write(f"Your age: {number}")
    st.write(f"Birth date: {date}")
    st.balloons()


# dropdown(selectbox)
st.selectbox("Select Gender",['Male','Female'])


# file uploader
file=st.file_uploader("Select FIle",type='csv')

if file is not None:
    df=pd.read_csv(file)
    st.dataframe(df.describe())
