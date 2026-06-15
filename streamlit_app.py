import streamlit as st
import pandas as pd

# 1. 앱 제목 및 설정
st.set_page_config(page_title="시험 성적 분석기", layout="centered")
st.title("📊 시험 성적 입력 및 분석")
st.markdown("각 과목의 성적을 입력하면 평균과 합격 여부를 분석해 드립니다.")
st.divider()

# 2. 기준값 설정 및 과목 정의
CUTOFF_AVERAGE = 80
subjects = ["국어", "수학", "영어", "과학"]
score_dict = {}

# 3. 사용자 입력 (Sidebar 또는 메인 화면에서 위젯으로 입력 받기)
st.subheader("📝 과목별 성적 입력")

# 깔끔한 배치를 위해 2열(Column)로 나누어 입력 받음
col1, col2 = st.columns(2)

for i, subject in enumerate(subjects):
    # 각 과목을 왼쪽, 오른쪽 열에 번갈아 배치
    with col1 if i % 2 == 0 else col2:
        # st.number_input을 사용해 0~100 사이의 숫자만 입력받도록 제한
        score = st.number_input(
            f"{subject} 성적 (0~100)",
            min_value=0,
            max_value=100,
            value=0,
            step=5,
            key=subject
        )
        score_dict[subject] = score

st.divider()

# 4. 핵심 로직 처리 및 결과 출력
if st.button("성적 분석하기", type="primary"):
    # 데이터 계산
    total_score = sum(score_dict.values())
    average = total_score / len(subjects)
    
    st.subheader("📈 분석 결과")
    
    # 결과를 표(DataFrame) 형태로 깔끔하게 시각화
    df = pd.DataFrame(list(score_dict.items()), columns=["과목", "점수"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # 총점과 평균을 메트릭(Metric) 형태로 표시
    m1, m2 = st.columns(2)
    m1.metric(label="총점", value=f"{total_score} 점")
    m2.metric(label="평균 점수", value=f"{average:.2f} 점")
    
    st.divider()
    
    # 합격 여부 판단 및 피드백
    if average >= CUTOFF_AVERAGE:
        st.success(f"🎉 **축하합니다!** 평균 {average:.2f}점으로 시험에 **통과(PASS)** 하셨습니다.")
    else:
        st.error(f"⚠️ 평균 {average:.2f}점으로 **재시험 대상자**입니다. 조금만 더 노력하세요! (기준: {CUTOFF_AVERAGE}점)")
