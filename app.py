import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 웹 페이지 기본 설정
st.set_page_config(page_title="학생 데이터 분석", layout="centered")
st.title("📊 학생 데이터 상호작용 대시보드")
st.markdown("아래에서 **X축**과 **Y축** 변수를 선택하면, **전공별**로 구분된 산점도가 실시간으로 그려집니다.")

# 2. 데이터 불러오기
@st.cache_data
def load_data():
    return pd.read_csv('6주차_실습4.csv')

try:
    df = load_data()
    numeric_columns = ['공부시간', '점수', '출석률', '게임시간', '스트레스지수']
    
    # 3. 사용자 선택 창 (UI) 만들기 - Tkinter의 콤보박스 역할
    col1, col2 = st.columns(2)
    with col1:
        x_val = st.selectbox("X축 변수 선택:", numeric_columns, index=0) # 기본: 공부시간
    with col2:
        y_val = st.selectbox("Y축 변수 선택:", numeric_columns, index=1) # 기본: 점수
        
    st.divider() # 구분선
    
    # 4. 동적 산점도 그리기 (디벨롭: 전공별 색상 구분 + 마우스 오버 효과)
    fig = px.scatter(
        df, 
        x=x_val, 
        y=y_val, 
        color='전공',            # 전공별로 색상을 다르게 칠함
        hover_data=['학생ID'],   # 마우스를 점에 올리면 학생ID가 뜸
        title=f"<b>[{x_val}]와(과) [{y_val}]의 상관관계</b>",
        template="plotly_white"
    )
    
    # 점 크기 및 디자인 세부 조정
    fig.update_traces(marker=dict(size=12, opacity=0.8, line=dict(width=1, color='DarkSlateGrey')))
    
    # 화면에 예쁘게 출력
    st.plotly_chart(fig, use_container_width=True)
    
except FileNotFoundError:
    st.error("데이터 파일을 찾을 수 없습니다. '6주차_실습4.csv' 파일이 같은 폴더에 있는지 확인해주세요.")