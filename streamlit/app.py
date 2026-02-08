import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")

st.write("Hello, this is my first Streamlit app!")

df= pd.DataFrame({
    'Column 1': [1, 2, 3, 4],
    'Column 2': ['A', 'B', 'C', 'D']
})
st.write(df)


chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)
st.line_chart(chart_data)


