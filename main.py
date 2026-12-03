import streamlit as st
st.title('지후김이 만든!')
st.write('나의 첫 웹앱!!!!')

import streamlit as st

# --------------------------------
# 1. 페이지 기본 설정
# --------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# --------------------------------
# 2. 앱 제목과 안내 문구
# --------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴 🍚")

st.write("오늘 가장 좋아하는 급식 메뉴에 하트를 눌러 주세요!")

st.divider()

# --------------------------------
# 3. 오늘의 급식 메뉴
# --------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# --------------------------------
# 4. 메뉴별 하트 개수 저장
# --------------------------------
# session_state를 사용하면 버튼을 눌러도
# 현재 접속 세션에서 하트 수가 유지됩니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu: 0 for menu in menus
    }

# --------------------------------
# 5. 메뉴와 하트 버튼 보여 주기
# --------------------------------
for i, menu in enumerate(menus):

    # 메뉴 이름과 버튼을 같은 줄에 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍽️ {menu}")

    with col2:
        # 하트 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.heart_counts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.heart_counts[menu] += 1
            st.rerun()

    st.divider()

# --------------------------------
# 6. 마무리 안내
# --------------------------------
st.markdown(
    "<h3 style='text-align: center;'>"
    "오늘도 맛있는 점심 먹어요! 💕"
    "</h3>",
    unsafe_allow_html=True
)

