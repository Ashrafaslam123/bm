import streamlit as st


height = st.number_input('Height')
weight = st.number_input('Weight')

if st.button('Calculate'):
    bmi = weight/(height**2)
    st.write(bmi)
else:
    st.write('please enter')