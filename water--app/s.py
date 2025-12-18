import streamlit as st
from datetime import datetime, timedelta
import os

# --------------------
# 페이지 기본 설정
# --------------------
st.set_page_config(
    page_title="물 한 컵 챌린지",
    page_icon="💧",
    layout="centered"
)

st.title("💧 물 한 컵 챌린지")
st.write("작은 실천으로 환경을 지켜요!")

# --------------------
# 한국 시간 기준 오늘 날짜
# --------------------
today = (datetime.utcnow() + timedelta(hours=9)).date()

# --------------------
# 현재 파일 기준 경로
# --------------------
BASE_DIR = os.path.dirname(__file__)

# --------------------
# 체크 항목
# --------------------
st.subheader("✅ 오늘의 물 절약 실천")

check_cup = st.checkbox("양치할 때 컵 사용하기")
check_shower = st.checkbox("샤워 시간 줄이기")
check_tap = st.checkbox("사용하지 않을 때 수도 잠그기")

# --------------------
# 실천 완료 버튼
# --------------------
if st.button("실천 완료 🎉"):
    num_checked = sum([check_cup, check_shower, check_tap])

    if num_checked > 0:
        st.success("오늘의 실천 완료! 정말 잘했어요 👏👏")

        # 체크 수에 따라 다른 이미지 표시
        if num_checked == 1:
            img_path = os.path.join(BASE_DIR, "clap_small.png")
        elif num_checked == 2:
            img_path = os.path.join(BASE_DIR, "clap_medium.png")
        else:  # 3개 체크
            img_path = os.path.join(BASE_DIR, "clap_big.png")

        st.image(img_path, width=250)

        # 오늘 실천한 항목 보여주기
        st.write("### 🌱 오늘 실천한 내용")
        if check_cup:
            st.write("✔️ 양치할 때 컵 사용하기")
        if check_shower:
            st.write("✔️ 샤워 시간 줄이기")
        if check_tap:
            st.write("✔️ 수도 잠그기")

    else:
        # 체크를 하나도 안 했을 때 보여줄 이미지와 메시지
        st.info("오늘은 아무 항목도 체크하지 않았어요 😅 그래도 하루를 시작했네요!")
        st.image(os.path.join(BASE_DIR, "clap_none.png"), width=250)

# --------------------
# 오늘 날짜 표시
# --------------------
st.divider()
st.caption(f"📅 오늘 날짜: {today}")
