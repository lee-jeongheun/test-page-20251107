import random
from collections import Counter

import streamlit as st

st.title("� 주사위 굴리기 앱")
st.write("간단한 주사위를 굴려서 결과와 총합, 빈도를 확인해보세요.")

# 입력 UI
cols = st.columns(3)
with cols[0]:
    num = st.number_input("굴릴 주사위 개수", min_value=1, max_value=20, value=2, step=1)
with cols[1]:
    sides = st.selectbox("주사위 면 수", options=[4, 6, 8, 10, 12, 20], index=1)
with cols[2]:
    use_seed = st.checkbox("난수 시드 고정 (디버그용)", value=False)

seed = None
if use_seed:
    seed = st.number_input("시드 값", value=0, step=1)

DICE_EMOJI = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}

if st.button("굴려보기!"):
    if seed is not None and use_seed:
        random.seed(int(seed))

    rolls = [random.randint(1, int(sides)) for _ in range(int(num))]
    total = sum(rolls)

    st.subheader("결과")
    # 면수가 6일 때는 유니코드 주사위 아이콘을 함께 보여줌
    if sides == 6:
        faces = " ".join(DICE_EMOJI.get(r, str(r)) for r in rolls)
        st.write(faces)
    st.write("수치 결과:", ", ".join(str(r) for r in rolls))
    st.markdown(f"**총합: {total}**")

    # 빈도 출력
    counts = Counter(rolls)
    st.write("값별 빈도:")
    rows = []
    for v in range(1, int(sides) + 1):
        if counts.get(v, 0) > 0:
            rows.append({"값": v, "빈도": counts[v]})
    if rows:
        st.table(rows)
    else:
        st.write("아직 굴린 결과가 없습니다.")

    # 간단한 팁
    st.caption("팁: 면 수를 변경해 다양한 주사위를 시뮬레이션해보세요.")
