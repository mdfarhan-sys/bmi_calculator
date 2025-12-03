# wt=float(input('enter wt in kg :'))
# hei=float(input("enter weight in mtr:"))
# bmi=wt/(hei**2)
# print(f'Your BMI is : {bmi}')

import streamlit as st
weigh=st.number_input('Enter weight in kg:')
height=st.number_input('Enter height in mtr :')
if st.button('Calculate'):
    bmi=weigh/(height**2)
    st.write(bmi)