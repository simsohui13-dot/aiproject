import streamlit as st
from google import genai
from google.genai import types

# 페이지 기본 설정
st.set_page_config(
    page_title="AI 교육 소감문 작성기",
    page_icon="✍️",
    layout="centered"
)

# 30개 핵심 단어 데이터 (카테고리별 정렬)
VOCAB_CATEGORIES = {
    "1. 배움과 깨달음 (역량 강화)": {
        "통찰": "사물이나 현상의 본질을 꿰뚫어 봄",
        "식견": "학식과 견문을 아우르는 깊이 있는 눈",
        "함양": "능력이나 품성 등을 길러서 키움",
        "습득": "학문이나 기술 등을 배워서 자기 것으로 만듦",
        "내면화": "외부의 가치나 지식을 자신의 것으로 깊이 받아들임",
        "전환점": "어떤 흐름이나 생각이 크게 바뀌는 계기"
    },
    "2. 성장과 변화 (자기 발전)": {
        "도약": "더 높은 단계로 힘차게 나아감",
        "발판": "어떤 일을 이루는 데 바탕이 되는 기회나 수단",
        "원동력": "어떤 일을 추진해 나가는 근본적인 힘",
        "자양분": "성장이나 발전에 밑거름이 되는 요소",
        "극복": "어려운 여건이나 한계를 이겨 냄",
        "한계 돌파": "스스로 정해 둔 선이나 어려움을 넘어섬"
    },
    "3. 태도와 자세 (마음가짐)": {
        "초심": "처음에 품었던 순수하고 열정적인 마음",
        "겸허함": "자신을 낮추고 남의 의견을 받아들이는 태도",
        "성찰": "자신의 마음을 반성하고 깊이 살핌",
        "주체적": "남에게 끌려다니지 않고 스스로 중심이 되어 행동하는 모습",
        "열정": "어떤 일에 열렬한 애정을 가지고 열중하는 마음",
        "책임감": "맡은 바 임무를 다하려는 마음가짐"
    },
    "4. 협력과 관계 (공동체 활동)": {
        "시너지": "여럿이 힘을 합쳐 개개인의 합보다 더 큰 효과를 냄",
        "유대감": "서로 깊이 연결되어 있다는 친밀한 느낌",
        "소통": "뜻이 서로 통하여 오해가 없음",
        "배려": "도와주거나 보살펴 주려고 마음을 씀",
        "화합": "서로 뜻이 맞아 화목하게 어울림",
        "동반 성장": "혼자만이 아니라 주변 사람들과 함께 발전함"
    },
    "5. 감동과 다짐 (마무리 표현)": {
        "값진": "매우 소중하고 보람 있는",
        "뜻깊은": "의미가 깊고 중요한",
        "밑거름": "어떤 일을 이루는 데 기초가 되는 바탕",
        "이정표": "앞으로 나아갈 방향을 알려 주는 기준",
        "정진": "마음을 가다듬고 한결같이 힘써 나아감",
        "실천": "생각한 바를 실제로 행함"
    }
}

# 앱 타이틀 및 안내
st.title("✍️ AI 교육 소감문 작성기")
st.markdown("최신 **Gemini 4** 모델을 활용하여 교육 소감문을 쉽고 완성도 높게 작성해 보세요.")
st.divider()

# 1. 기본 정보 입력
st.subheader("1️⃣ 기본 정보 입력")
col1, col2 = st.columns([2, 1])

with col1:
    edu_name = st.text_input(
        "어떤 교육의 소감문인가요? (필수)",
        placeholder="예: 신입사원 역량 강화 워크숍, 리더십 특강 등"
    )

with col2:
    char_limit = st.number_input(
        "목표 글자 수 (공백 포함)",
        min_value=100,
        max_value=5000,
        value=500,
        step=50
    )

st.divider()

# 2. 필수 포함 단어 선택 (5~20개)
st.subheader("2️⃣ 소감문에 녹여낼 핵심 단어 선택 (5개 ~ 20개)")
st.caption("각 카테고리를 눌러 단어의 뜻을 확인하고 원하는 단어를 체크해 주세요.")

selected_words = []

for category, words_dict in VOCAB_CATEGORIES.items():
    with st.expander(category, expanded=True):
        cols = st.columns(2)
        for idx, (word, meaning) in enumerate(words_dict.items()):
            with cols[idx % 2]:
                if st.checkbox(f"**{word}**: {meaning}", key=f"chk_{word}"):
                    selected_words.append(word)

# 선택된 단어 개수 상태 표시
word_count = len(selected_words)
if word_count < 5:
    st.warning(f"현재 **{word_count}개** 선택됨 — 최소 **5개** 이상 선택해 주세요.")
elif word_count > 20:
    st.error(f"현재 **{word_count}개** 선택됨 — 최대 **20개**까지만 선택할 수 있습니다.")
else:
    st.success(f"현재 **{word_count}개** 선택됨: {', '.join(selected_words)}")

st.divider()

# 3. 간단한 소감 입력 (선택사항)
st.subheader("3️⃣ 나만의 간단한 소감 메모 (선택사항)")
user_note = st.text_area(
    "교육 중 인상 깊었던 내용이나 꼭 들어가야 할 개인적인 경험을 자유롭게 적어주세요.",
    placeholder="예: 조별 활동에서 팀원들과 아이디어를 모으는 과정이 특히 기억에 남았고, 앞으로 현업에서 배운 내용을 바로 적용해 보고 싶습니다.",
    height=120
)

st.divider()

# 4. 생성 버튼 및 Gemini API 호출
if st.button("✨ 소감문 생성하기", type="primary", use_container_width=True):
    # 유효성 검사
    if not edu_name.strip():
        st.error("교육명을 입력해 주세요.")
    elif not (5 <= word_count <= 20):
        st.error("핵심 단어는 최소 5개에서 최대 20개까지 선택해야 합니다.")
    else:
        # API 키 로드 확인 (Streamlit Secrets: gamini_api)
        if "gamini_api" not in st.secrets:
            st.error("Streamlit Secrets에 'gamini_api' 키가 설정되어 있지 않습니다.")
            st.stop()

        with st.spinner("최신 Gemini 4 모델로 소감문을 작성하고 있습니다..."):
            try:
                client = genai.Client(api_key=st.secrets["gamini_api"])

                prompt = f"""
당신은 한국어 글쓰기 및 교육 소감문 작성 전문가입니다.
아래 조건에 맞춰 완성도 높은 교육 소감문을 작성해 주세요.

[작성 조건]
1. 교육명: {edu_name}
2. 목표 글자 수: 공백 포함 약 {char_limit}자 내외 (목표 글자 수의 ±10% 이내로 분량을 엄격히 맞춰주세요.)
3. 필수 포함 단어 ({word_count}개): {', '.join(selected_words)}
   - 위 단어들을 모두 빠짐없이 본문에 자연스럽게 녹여내세요. 억지로 나열하지 말고 문맥에 맞게 사용하세요.
4. 사용자 추가 메모: {user_note if user_note.strip() else "없음 (교육명과 선택한 단어들을 바탕으로 보편적이고 진정성 있게 구성할 것)"}

[출력 형식]
- 제목이나 인사말 없이 **소감문 본문만** 출력하세요.
- 문단을 적절히 나누어 가독성을 높여주세요.
"""

                response = client.models.generate_content(
                    model="gemini-4-hydrogen",  # 최신 모델 적용
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                    )
                )

                result_text = response.text.strip()
                actual_len = len(result_text)

                st.subheader("📝 완성된 소감문")
                st.info(f"생성된 글자 수: **공백 포함 {actual_len}자** (목표: {char_limit}자)")

                # 본문 텍스트 박스
                st.text_area("소감문 확인 및 수정", value=result_text, height=300)

                with st.expander("📋 원클릭 복사용 보기 (우측 상단 복사 아이콘 클릭)"):
                    st.code(result_text, language=None)

                # 텍스트 파일 다운로드 버튼
                st.download_button(
                    label="📥 텍스트 파일(.txt)로 다운로드",
                    data=result_text,
                    file_name=f"{edu_name.strip()}_소감문.txt",
                    mime="text/plain",
                    use_container_width=True
                )

            except Exception as e:
                st.error(f"소감문 생성 중 오류가 발생했습니다: {e}")
