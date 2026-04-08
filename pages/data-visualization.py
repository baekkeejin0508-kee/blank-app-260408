import streamlit as st
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from pathlib import Path

matplotlib.use('Agg')  # 백엔드 설정
font_path = Path(__file__).resolve().parents[1] / "fonts" / "NotoSansKR-Regular.ttf"
if font_path.exists():
    fm.fontManager.addfont(str(font_path))
    plt.rcParams['font.family'] = 'Noto Sans KR'
else:
    plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

import plotly.express as px
import altair as alt

st.title("Data Visualization Examples")

st.markdown("""
이 페이지에서는 다양한 데이터 시각화 예시를 보여줍니다.
사용자가 데이터를 업로드하거나 샘플 데이터를 선택할 수 있습니다.
""")

# 데이터 입력 섹션
st.header("데이터 입력")

data_option = st.radio("데이터 선택 방법:", ["샘플 데이터", "CSV 파일 업로드", "수동 입력"])

df = None

if data_option == "샘플 데이터":
    sample_data = st.selectbox("샘플 데이터 선택:", ["랜덤 데이터", "주식 데이터", "판매 데이터"])
    if sample_data == "랜덤 데이터":
        np.random.seed(42)
        df = pd.DataFrame({
            'x': np.arange(100),
            'y': np.random.randn(100).cumsum(),
            'category': np.random.choice(['A', 'B', 'C'], 100)
        })
    elif sample_data == "주식 데이터":
        dates = pd.date_range('2023-01-01', periods=100)
        df = pd.DataFrame({
            'date': dates,
            'price': 100 + np.random.randn(100).cumsum(),
            'volume': np.random.randint(1000, 10000, 100)
        })
    elif sample_data == "판매 데이터":
        df = pd.DataFrame({
            'product': ['A', 'B', 'C', 'D', 'E'] * 20,
            'sales': np.random.randint(10, 100, 100),
            'region': np.random.choice(['북미', '유럽', '아시아'], 100)
        })

elif data_option == "CSV 파일 업로드":
    uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=['csv'])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("파일이 업로드되었습니다!")

elif data_option == "수동 입력":
    st.subheader("데이터 수동 입력")
    num_rows = st.number_input("행 수", min_value=1, max_value=100, value=5)
    num_cols = st.number_input("열 수", min_value=1, max_value=10, value=3)

    if st.button("데이터 생성"):
        df = pd.DataFrame(np.random.randn(num_rows, num_cols), columns=[f'열{i+1}' for i in range(num_cols)])

if df is not None:
    st.subheader("데이터 미리보기")
    st.dataframe(df.head())

    # 시각화 섹션
    st.header("데이터 시각화")

    chart_type = st.selectbox("차트 유형 선택:", [
        "라인 차트", "바 차트", "산점도", "히스토그램",
        "박스 플롯", "히트맵", "파이 차트", "영역 차트"
    ])

    if chart_type == "라인 차트":
        if len(df.columns) >= 2:
            x_col = st.selectbox("X축 컬럼:", df.columns)
            y_col = st.selectbox("Y축 컬럼:", df.columns)
            if x_col != y_col:
                st.line_chart(df.set_index(x_col)[y_col])

                # Plotly 버전
                fig = px.line(df, x=x_col, y=y_col, title="Plotly 라인 차트")
                st.plotly_chart(fig)

    elif chart_type == "바 차트":
        if len(df.columns) >= 2:
            x_col = st.selectbox("X축 컬럼:", df.columns)
            y_col = st.selectbox("Y축 컬럼:", df.columns)
            if x_col != y_col:
                st.bar_chart(df.set_index(x_col)[y_col])

                # Plotly 버전
                fig = px.bar(df, x=x_col, y=y_col, title="Plotly 바 차트")
                st.plotly_chart(fig)

    elif chart_type == "산점도":
        if len(df.columns) >= 2:
            x_col = st.selectbox("X축 컬럼:", df.columns)
            y_col = st.selectbox("Y축 컬럼:", df.columns)
            if x_col != y_col:
                fig = px.scatter(df, x=x_col, y=y_col, title="산점도")
                st.plotly_chart(fig)

    elif chart_type == "히스토그램":
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            col = st.selectbox("컬럼 선택:", numeric_cols)
            fig = px.histogram(df, x=col, title="히스토그램")
            st.plotly_chart(fig)

    elif chart_type == "박스 플롯":
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            col = st.selectbox("컬럼 선택:", numeric_cols)
            fig = px.box(df, y=col, title="박스 플롯")
            st.plotly_chart(fig)

    elif chart_type == "히트맵":
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) >= 2:
            fig = px.imshow(numeric_df.corr(), title="상관관계 히트맵")
            st.plotly_chart(fig)

    elif chart_type == "파이 차트":
        if len(df.columns) >= 2:
            label_col = st.selectbox("레이블 컬럼:", df.columns)
            value_col = st.selectbox("값 컬럼:", df.select_dtypes(include=[np.number]).columns)
            if label_col != value_col:
                fig = px.pie(df, names=label_col, values=value_col, title="파이 차트")
                st.plotly_chart(fig)

    elif chart_type == "영역 차트":
        if len(df.columns) >= 2:
            x_col = st.selectbox("X축 컬럼:", df.columns)
            y_col = st.selectbox("Y축 컬럼:", df.columns)
            if x_col != y_col:
                st.area_chart(df.set_index(x_col)[y_col])

    # Matplotlib 예시
    st.subheader("Matplotlib 차트 예시")
    if len(df.select_dtypes(include=[np.number]).columns) >= 2:
        fig, ax = plt.subplots(figsize=(10, 6))
        numeric_cols = df.select_dtypes(include=[np.number]).columns[:2]
        ax.plot(df[numeric_cols[0]], df[numeric_cols[1]])
        ax.set_xlabel(numeric_cols[0])
        ax.set_ylabel(numeric_cols[1])
        ax.set_title("Matplotlib 라인 차트")
        st.pyplot(fig)

    # Altair 예시
    st.subheader("Altair 차트 예시")
    if len(df.columns) >= 2:
        chart = alt.Chart(df).mark_circle().encode(
            x=df.columns[0],
            y=df.columns[1],
            tooltip=df.columns.tolist()
        ).interactive()
        st.altair_chart(chart, width='stretch')

else:
    st.info("데이터를 선택하거나 입력해주세요.")