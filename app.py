import streamlit as st
from collections import defaultdict, Counter
import random

st.set_page_config(page_title="나는 어떤 야구팀에 어울릴까?", page_icon="⚾", layout="centered")

# ---------- Styling ----------
st.markdown("""
    <style>
    .main > div {padding-top: 1rem;}
    .stProgress > div > div > div > div { transition: width 0.4s ease; }
    .result-card {
        padding: 1rem 1.2rem;
        border-radius: 16px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.06);
        background: white;
    }
    .title {
        font-size: 1.75rem; font-weight: 800; margin-bottom: .25rem;
    }
    .subtitle {
        color: #6b7280; margin-top: -.25rem;
    }
    .pill {
        display:inline-block; padding:.25rem .6rem; border-radius:9999px;
        background:#f3f4f6; margin-right:.25rem; font-size:.85rem;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- Data ----------
teams = ["LG 트윈스", "한화 이글스", "KT 위즈", "키움 히어로즈", "두산 베어스"]

team_info = {
    "LG 트윈스": ("밸런스 / 리더십 / 체계", ["리더십", "체계", "밸런스"]),
    "한화 이글스": ("도전 / 성장 / 언더독", ["도전", "성장", "언더독"]),
    "KT 위즈": ("새로움 / 끈기 / 즉흥성", ["새로움", "끈기", "유연"]),
    "키움 히어로즈": ("데이터 / 합리 / 성과", ["데이터", "합리", "성과"]),
    "두산 베어스": ("안정 / 팀워크 / 실수 최소", ["안정", "팀워크", "꾸준"]),
}

# 질문: True(첫 선택) -> A팀 +1, False(두 번째 선택) -> B팀 +1
questions = [
    # 1
    ("나는 팀에서 중심을 잡고 분위기를 리드하는 걸 좋아한다.",
     "LG 트윈스", "두산 베어스"),
    # 2
    ("실패해도 웃으면서 다시 도전하는 게 내 스타일이다.",
     "한화 이글스", "두산 베어스"),
    # 3
    ("나는 감정보다는 데이터나 논리에 따라 판단하는 편이다.",
     "키움 히어로즈", "한화 이글스"),
    # 4
    ("새로운 시도나 변화를 두려워하지 않는다.",
     "KT 위즈", "두산 베어스"),
    # 5
    ("주변 사람들에게 따뜻하고 정이 많다는 말을 자주 듣는다.",
     "한화 이글스", "키움 히어로즈"),
    # 6
    ("계획을 세워 체계적으로 움직이는 걸 좋아한다.",
     "LG 트윈스", "KT 위즈"),
    # 7
    ("팀워크보다는 개인의 성과가 중요하다고 생각한다.",
     "키움 히어로즈", "LG 트윈스"),
    # 8
    ("나는 조용하지만 끈기 있게 끝까지 버티는 스타일이다.",
     "KT 위즈", "한화 이글스"),
    # 9
    ("내가 속한 팀이 어려움에 처했을 때, 나는…",
     "두산 베어스", "LG 트윈스"),  
    # 10
    ("나는 언더독의 이야기에 끌린다.",
     "한화 이글스", "두산 베어스"),
]

# ---------- State ----------
num_q = len(questions)
if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(questions)

# ---------- Header ----------
st.markdown('<div class="title">⚾나는 어떤 야구팀에 어울릴까?⚾ </div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">(LG / 한화 / KT / 키움 / 두산) 중에서만 결과가 나옵니다.</div>', unsafe_allow_html=True)

# 진행도
num_answered = sum(a is not None for a in st.session_state.answers)
st.progress(num_answered / len(questions))

# ---------- Questions UI ----------
with st.form("quiz"):
    for idx, (q, team_true, team_false) in enumerate(questions, start=1):
        # 문항별 설명(선택지 레이블)
        if idx == 2:
            labels = ("그렇다", "실수는 최소화 해야 한다")
        elif idx == 3:
            labels = ("그렇다", "아니다")
        elif idx == 4:
            labels = ("그렇다", "익숙한 방식을 지킨다")
        elif idx == 5:
            labels = ("그렇다", "아니다")
        elif idx == 6:
            labels = ("그렇다", "즉흥적인게 더 재밌다")
        elif idx == 7:
            labels = ("그렇다", "아니다")
        elif idx == 8:
            labels = ("그렇다", "아니다")
        elif idx == 9:
            labels = ("분위기를 띄운다", "묵묵히 돕는다")
        elif idx == 10:
            labels = ("그렇다", "아니다")
        else:
            labels = ("맞다", "아니다")

        st.markdown(f"**{idx}. {q}**")
        choice = st.radio(
            label=f"q{idx}", 
            options=["선택 안함", labels[0], labels[1]], 
            key=f"q_{idx}", 
            index=0,
            horizontal=True
        )
        if choice == labels[0]:
            st.session_state.answers[idx-1] = True
        elif choice == labels[1]:
            st.session_state.answers[idx-1] = False
        else:
            st.session_state.answers[idx-1] = None

        st.divider()

    cols = st.columns([1,1,1])
    with cols[0]:
        submitted = st.form_submit_button("결과 보기")

# ---------- Helpers ----------
def compute_scores(answers):
    scores = defaultdict(int)
    detail = []
    for ans, (q, t_true, t_false) in zip(answers, questions):
        if ans is True:
            scores[t_true] += 1
            detail.append((q, t_true))
        elif ans is False:
            scores[t_false] += 1
            detail.append((q, t_false))
        else:
            detail.append((q, None))
    return scores, detail


# ---------- Scoring ----------
if submitted:
    if any(a is None for a in st.session_state.answers):
        st.warning("모든 문항에 답해주세요!")
    else:
        scores, detail = compute_scores(st.session_state.answers)
        if not scores:
            st.error("점수가 계산되지 않았습니다. 다시 시도해주세요.")
        else:
            max_score = max(scores.values())
            top = [t for t, s in scores.items() if s == max_score]

            # ---------- Result Card ----------
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            if len(top) == 1:
                winner = top[0]
                tagline, pills = team_info.get(winner, ("", []))
                st.markdown(f"### 🏆 당신과 가장 잘 어울리는 팀은 **{winner}**!")
                if tagline:
                    st.caption(tagline)
                if pills:
                    st.markdown(" ".join([f"<span class='pill'>#{p}</span>" for p in pills]), unsafe_allow_html=True)
            else: # 동점
                win_inx = random.randrange(0, len(top))
                winner = top[win_inx]
                tagline, pills = team_info.get(winner, ("", []))
                st.markdown(f"### 🏆 당신과 가장 잘 어울리는 팀은 **{winner}**!")
                if tagline:
                    st.caption(tagline)
                if pills:
                    st.markdown(" ".join([f"<span class='pill'>#{p}</span>" for p in pills]), unsafe_allow_html=True)

            # ---------- Breakdown ----------
            with st.expander("상세 채점 보기"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**팀별 점수**")
                    st.bar_chart(Counter(scores))
                with col2:
                    st.write("**문항별 반영 팀**")
                    for i, (q, picked_team) in enumerate(detail, start=1):
                        if picked_team is None:
                            st.write(f"{i}. {q} → (미응답)")
                        else:
                            st.write(f"{i}. {q} → **{picked_team}**")

            st.info("팀별 점수가 동일한 경우 랜덤으로 선택됩니다.")
            st.success("테스트가 끝나면 페이지 새로고침(F5) 으로 초기화할 수 있습니다.")

# ---------- Sidebar ----------
with st.sidebar:
    st.header("INFO")
    st.write("페이지 새로고침 시 모든 문항이 초기화 됩니다.")
    st.caption("made by ISH")
