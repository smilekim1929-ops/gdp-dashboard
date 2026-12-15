import streamlit as st

st.set_page_config(
    page_title="MATH SECRET AGENCY : 비밀 요원 수학 암호국",
    page_icon="🕵️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 50% 0%, #172b45 0%, transparent 58%),
            linear-gradient(145deg, #080d17 0%, #101a2b 55%, #080d17 100%);
        color: #f3f6fb;
    }
    section[data-testid="stSidebar"] {
        background: #0b1422;
        border-right: 1px solid #31445e;
    }
    [data-testid="stHeader"] {
        background: rgba(8, 13, 23, 0.75);
    }
    .block-container {
        max-width: 820px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }
    .agency-label {
        color: #c7ff4a;
        font-size: 0.9rem;
        font-weight: 800;
        letter-spacing: 0.18em;
        text-align: center;
    }
    .agency-title {
        color: #f5f7fb;
        font-size: clamp(2.2rem, 7vw, 4rem);
        font-weight: 900;
        letter-spacing: 0.04em;
        line-height: 1.1;
        margin: 0.6rem 0;
        text-align: center;
    }
    .agency-subtitle {
        color: #f5d547;
        font-size: 1.25rem;
        font-weight: 750;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    .agency-card {
        background: rgba(18, 30, 48, 0.94);
        border: 1px solid #31445e;
        border-left: 5px solid #c7ff4a;
        border-radius: 12px;
        color: #edf2f8;
        line-height: 1.75;
        margin: 1.2rem 0;
        padding: 1.2rem 1.4rem;
    }
    .agency-card strong {
        color: #c7ff4a;
    }
    .mission-card {
        background: rgba(18, 30, 48, 0.96);
        border: 1px solid #f5d547;
        border-radius: 14px;
        margin-top: 1.4rem;
        padding: 1.4rem;
    }
    .mission-label {
        color: #f5d547;
        font-size: 0.85rem;
        font-weight: 800;
        letter-spacing: 0.15em;
    }
    .terminal-line {
        color: #c7ff4a;
        font-family: monospace;
        font-size: 0.9rem;
        margin-top: 1.5rem;
        text-align: center;
    }
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea {
        background: #101a2b;
        border: 1px solid #52647a;
        border-radius: 9px;
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc;
        caret-color: #c7ff4a;
        min-height: 3.2rem;
        font-size: 1.1rem;
    }
    [data-testid="stTextInput"] input::placeholder,
    [data-testid="stTextArea"] textarea::placeholder {
        color: #b7c5d8 !important;
        -webkit-text-fill-color: #b7c5d8;
        opacity: 1;
    }
    [data-testid="stFormSubmitButton"] button,
    [data-testid="stButton"] button {
        background: #c7ff4a;
        border: 0;
        border-radius: 9px;
        color: #101522;
        font-size: 1.05rem;
        font-weight: 800;
        min-height: 3.2rem;
        width: 100%;
    }
    [data-testid="stFormSubmitButton"] button:hover,
    [data-testid="stButton"] button:hover {
        background: #d7ff78;
        border: 0;
        color: #101522;
    }
    [data-testid="stCode"] code {
        font-size: 1.15rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "agent_name" not in st.session_state:
    st.session_state.agent_name = ""
if "missions_completed" not in st.session_state:
    st.session_state.missions_completed = 0
if "grading_feedback" not in st.session_state:
    st.session_state.grading_feedback = ""
if "grading_feedback_type" not in st.session_state:
    st.session_state.grading_feedback_type = ""
if "cipher_result" not in st.session_state:
    st.session_state.cipher_result = None

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
missions = [
    {
        "title": "숫자의 비밀",
        "description": (
            "알파벳 순서에 따라 각 문자를 숫자로 바꿔 보세요. "
            "숫자 하나가 알파벳 한 글자를 나타냅니다."
        ),
        "cipher": "3 - 1 - 20",
        "answer": "CAT",
        "hints": [
            "암호 숫자 하나는 알파벳 한 글자와 짝을 이룹니다.",
            "알파벳 대응표에서 각 숫자가 가리키는 문자를 찾아보세요.",
            "3은 C, 1은 A, 20은 T에 해당합니다.",
        ],
    },
    {
        "title": "사라진 숫자",
        "description": (
            "각 암호 숫자는 원래 문자 번호에 3을 더해 만든 값입니다. "
            "암호를 풀 때는 각 숫자에서 3을 빼 원래 번호를 구한 뒤, "
            "대응표에서 문자를 찾아보세요."
        ),
        "cipher": "16 - 4 - 23 - 11",
        "answer": "MATH",
        "hints": [
            "암호 숫자와 알파벳 대응표의 숫자를 비교해 보세요.",
            "암호 숫자는 원래 숫자보다 3만큼 큽니다. 반대 계산을 해 보세요.",
            "16-3=13(M), 4-3=1(A), 23-3=20(T), 11-3=8(H)입니다.",
        ],
    },
    {
        "title": "두 배의 암호",
        "description": (
            "원래 숫자에 2를 곱하고 1을 더해 암호를 만들었습니다. "
            "거꾸로 계산해 원래 숫자를 찾은 뒤 문자로 바꾸세요."
        ),
        "cipher": "7 - 11 - 15",
        "answer": "CEG",
        "hints": [
            "각 암호 숫자는 원래 숫자에서 두 단계 계산을 거친 결과입니다.",
            "거꾸로 계산하려면 먼저 1을 빼고 2로 나누세요.",
            "7→3, 11→5, 15→7로 되돌아갑니다. 대응표에서 찾아보세요.",
        ],
    },
    {
        "title": "최종 비밀 메시지",
        "description": (
            "앞선 두 임무의 규칙을 이어서 사용한 암호입니다. "
            "계산을 만든 순서와 반대로 되돌려 각 숫자를 문자로 바꿔 보세요."
        ),
        "cipher": "9 - 21 - 17 - 35 - 47",
        "answer": "AGENT",
        "hints": [
            "암호 숫자가 26보다 클 수 있으니 연산을 먼저 되돌려 보세요.",
            "앞선 규칙을 거꾸로 적용하세요: 마지막의 +1과 ×2를 되돌린 뒤 +3을 되돌립니다.",
            "예를 들어 9에서 1을 빼고 2로 나누면 4, 여기서 3을 빼면 1(A)입니다.",
        ],
    },
]

st.markdown(
    """
    <div class="agency-label">CLASSIFIED • TRAINING DIVISION</div>
    <div class="agency-title">MATH SECRET AGENCY</div>
    <div class="agency-subtitle">비밀 요원 수학 암호국</div>
    """,
    unsafe_allow_html=True,
)

page = st.sidebar.radio(
    "작전 선택",
    options=["비밀 임무", "나만의 암호 제작소"],
)

if page == "나만의 암호 제작소":
    st.subheader("나만의 암호 제작소")
    st.write(
        "영어 메시지를 입력하고 암호 규칙을 선택해 나만의 비밀 암호를 만들어 보세요."
    )
    st.caption("영어 알파벳, 공백, 기본 문장 부호(.,!?'-)를 사용할 수 있습니다.")

    rule_options = [
        "규칙 A: 숫자에 2 더하기 (+2)",
        "규칙 B: 숫자에 3 더하기 (+3)",
        "규칙 C: 숫자에 2 곱하기 (×2)",
    ]
    with st.form("cipher_factory_form"):
        entered_message = st.text_area(
            "전달할 영어 단어나 문장",
            max_chars=200,
            placeholder="예: HELLO AGENT",
        )
        selected_rule = st.selectbox("암호 규칙 선택", rule_options)
        create_cipher = st.form_submit_button("나만의 암호 만들기")

    if create_cipher:
        original_message = " ".join(entered_message.strip().split())
        normalized_message = original_message.upper()
        allowed_punctuation = ".,!?'-"
        is_valid_message = all(
            ("A" <= character <= "Z")
            or character.isspace()
            or character in allowed_punctuation
            for character in normalized_message
        )
        has_letter = any("A" <= character <= "Z" for character in normalized_message)

        if not is_valid_message or not has_letter:
            st.session_state.cipher_result = None
            st.error("영어 알파벳이 들어간 단어나 문장을 입력해 주세요.")
        else:
            alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            process_rows = []
            encoded_words = []

            for word in normalized_message.split():
                encoded_characters = []
                for character in word:
                    if character not in alphabet:
                        if encoded_characters:
                            encoded_characters[-1] += character
                        else:
                            encoded_characters.append(character)
                        continue

                    original_number = alphabet.index(character) + 1
                    if selected_rule.startswith("규칙 A"):
                        raw_number = original_number + 2
                        calculation = f"{original_number} + 2 = {raw_number}"
                    elif selected_rule.startswith("규칙 B"):
                        raw_number = original_number + 3
                        calculation = f"{original_number} + 3 = {raw_number}"
                    else:
                        raw_number = original_number * 2
                        calculation = f"{original_number} × 2 = {raw_number}"

                    cipher_number = (raw_number - 1) % 26 + 1
                    wrapped_calculation = (
                        f"{raw_number} - 26 = {cipher_number}"
                        if raw_number > 26
                        else str(cipher_number)
                    )
                    cipher_letter = alphabet[cipher_number - 1]
                    encoded_characters.append(str(cipher_number))
                    process_rows.append(
                        {
                            "원래 글자": character,
                            "A=1 변환": original_number,
                            "규칙 계산": calculation,
                            "1~26 순환 적용": wrapped_calculation,
                            "암호 글자": cipher_letter,
                        }
                    )

                encoded_words.append("-".join(encoded_characters))

            st.session_state.cipher_result = {
                "original": original_message,
                "cipher": " / ".join(encoded_words),
                "rule": selected_rule,
                "process": process_rows,
            }

    if st.session_state.cipher_result:
        result = st.session_state.cipher_result
        st.success(f"암호를 만들었습니다. 선택한 규칙: {result['rule']}")
        original_column, cipher_column = st.columns(2)
        with original_column:
            st.markdown("#### 원래 메시지")
            st.info(result["original"])
        with cipher_column:
            st.markdown("#### 완성된 암호")
            st.code(result["cipher"], language=None)
            st.caption("암호 상자 오른쪽 위의 복사 아이콘을 눌러 복사할 수 있습니다.")

        st.markdown("#### 알파벳 변환 및 수학 계산 과정")
        st.dataframe(result["process"], hide_index=True, width="stretch")
        st.caption("공백은 / 로 표시하고, 입력한 문장 부호는 그대로 유지합니다.")
        st.caption("계산 결과가 26보다 크면 26을 빼서 1~26 범위로 순환합니다.")

elif not st.session_state.agent_name:
    st.markdown(
        """
        <div class="agency-card">
            <strong>신입 요원 모집 중!</strong><br>
            환영합니다. 수학적 규칙을 찾아 비밀 메시지를 해독할
            신입 비밀 요원을 찾고 있습니다. 먼저 요원 이름을 등록해 주세요.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("agent_assignment"):
        entered_name = st.text_input(
            "요원 이름",
            max_chars=20,
            placeholder="이름을 입력하세요",
        )
        submitted = st.form_submit_button("비밀 요원 임명받기")

    if submitted:
        if entered_name.strip():
            st.session_state.agent_name = entered_name.strip()
            st.rerun()
        else:
            st.error("요원 이름을 입력해 주세요.")

    st.markdown(
        '<div class="terminal-line">SECURE CONNECTION • AWAITING AGENT ID</div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        f"### 환영합니다, {st.session_state.agent_name} 요원!",
    )
    st.write("요원 임명이 완료되었습니다. 임무를 순서대로 해결해 보세요.")

    completed = st.session_state.missions_completed
    st.progress(completed / len(missions), text=f"임무 진행: {completed} / {len(missions)}")
    mission_status = []
    for index, mission in enumerate(missions):
        if index < completed:
            status = "✅ 완료"
        elif index == completed:
            status = "🟢 진행 중"
        else:
            status = "🔒 잠김"
        mission_status.append(f"**MISSION {index + 1:02}** · {mission['title']} · {status}")
    st.markdown("　　".join(mission_status))

    if completed < len(missions):
        mission = missions[completed]
        mission_number = completed + 1
        st.markdown(
            f"""
            <div class="mission-card">
                <div class="mission-label">MISSION {mission_number:02} • 기밀 임무</div>
                <h3>{mission["title"]}</h3>
                <p>{mission["description"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if mission_number in (1, 2):
            st.markdown("**숫자와 문자 사이의 대응표**")
            mapping_lines = [
                "   ".join(
                    f"{alphabet[index]}={index + 1}"
                    for index in range(start, min(start + 13, len(alphabet)))
                )
                for start in range(0, len(alphabet), 13)
            ]
            st.code("\n".join(mapping_lines))

        st.markdown("**암호 메시지**")
        st.code(mission["cipher"])
        hint_key = f"hint_level_{mission_number}"
        if hint_key not in st.session_state:
            st.session_state[hint_key] = 0
        hint_level = st.session_state[hint_key]
        if st.button(
            "힌트 보기" if hint_level < 3 else "힌트를 모두 확인했습니다",
            key=f"hint_button_{mission_number}",
            disabled=hint_level >= 3,
        ):
            st.session_state[hint_key] += 1
            st.session_state.grading_feedback = ""
            st.session_state.grading_feedback_type = ""
            hint_level = st.session_state[hint_key]

        for index, hint in enumerate(mission["hints"][:hint_level], start=1):
            st.info(f"힌트 {index}: {hint}")

        with st.form(f"mission_form_{mission_number}"):
            answer = st.text_input(
                "해독한 정답을 입력하세요",
                placeholder="알파벳으로 입력",
                key=f"mission_answer_{mission_number}",
            )
            submitted = st.form_submit_button("정답 확인")

        if submitted:
            if answer.strip().upper() == mission["answer"]:
                st.session_state.missions_completed += 1
                st.session_state.grading_feedback = (
                    "임무 성공! 다음 단계로 이동하세요!"
                )
                st.session_state.grading_feedback_type = "success"
                st.rerun()
            else:
                st.session_state.grading_feedback = (
                    "아쉽지만 아직 암호가 풀리지 않았어요. 다시 도전해 보세요!"
                )
                st.session_state.grading_feedback_type = "error"
    else:
        st.balloons()
        st.success(f"최종 임무 성공, {st.session_state.agent_name} 요원!")
        st.markdown(
            """
            <div class="mission-card">
                <div class="mission-label">ALL MISSIONS COMPLETE</div>
                <h3>비밀 메시지를 해독했습니다!</h3>
                <p>최종 메시지는 <strong>AGENT</strong>입니다.</p>
                <p>네 가지 수학 규칙을 모두 찾아냈습니다. 훌륭한 임무 수행입니다!</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.session_state.grading_feedback:
        if st.session_state.grading_feedback_type == "success":
            st.success(st.session_state.grading_feedback)
        else:
            st.error(st.session_state.grading_feedback)

    if st.button("다른 요원으로 다시 시작"):
        st.session_state.agent_name = ""
        st.session_state.missions_completed = 0
        st.session_state.grading_feedback = ""
        st.session_state.grading_feedback_type = ""
        for mission_number in range(1, len(missions) + 1):
            st.session_state.pop(f"hint_level_{mission_number}", None)
        st.rerun()
