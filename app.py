import streamlit as st
st.header("간단한 계산기")

num1 = st.number_input("첫 번째 숫자 입력: ", value = 0.0)
num2 = st.number_input("두 번째 숫자 입력: ", value = 0.0)

if st.button("더하기"):
    st.success(f"계산 결과는 {num1+num2}")
if st. button("빼기"):
    st.success(f"계산된 결과는 {num1-num2}")
if st. button("곱하기"):
    st.success(f"계산된 결과는 {num1*num2}")
if st. button("빼기"):
    st.success(f"계산된 결과는 {num1/num2}")
    if num2 != 0:
        st.success(f"결과는 {num1/num2}")
    else:
        st.error("나눌수 없습니다")