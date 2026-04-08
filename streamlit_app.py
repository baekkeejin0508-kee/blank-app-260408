import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Streamlit Elements Demo")

st.header("텍스트 요소들")
st.subheader("서브헤더")
st.write("일반 텍스트")
st.markdown("**마크다운** 텍스트")

st.header("입력 위젯들")
name = st.text_input("이름을 입력하세요")
age = st.number_input("나이를 입력하세요", min_value=0, max_value=120)
option = st.selectbox("선택하세요", ["옵션1", "옵션2", "옵션3"])
multi = st.multiselect("여러 개 선택", ["A", "B", "C"])
slider_val = st.slider("슬라이더", 0, 100, 50)
check = st.checkbox("체크박스")
radio = st.radio("라디오 버튼", ["선택1", "선택2"])

if st.button("버튼 클릭"):
    st.write("버튼이 클릭되었습니다!")

st.header("데이터 표시")
df = pd.DataFrame(np.random.randn(10, 3), columns=['A', 'B', 'C'])
st.dataframe(df)
st.table(df.head())

st.header("차트")
fig, ax = plt.subplots()
ax.plot([1,2,3,4], [1,4,2,3])
st.pyplot(fig)

st.header("레이아웃")
col1, col2 = st.columns(2)
with col1:
    st.write("왼쪽 컬럼")
with col2:
    st.write("오른쪽 컬럼")

with st.sidebar:
    st.write("사이드바")
