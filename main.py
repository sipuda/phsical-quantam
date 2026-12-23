import streamlit as st
import pandas as pd
import numpy as np

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="디피-헬만 키 교환의 양자적 붕괴와 차세대 보안 전략",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. 가독성 극대화 다크/네이비 테마 CSS (모든 글자 색상 명확하게 고정)
st.markdown("""
<style>
    /* 전체 배경 및 기본 텍스트 색상 강제 지정 */
    .stApp {
        background-color: #0b1120 !important;
        color: #f8fafc !important;
    }
    p, li, span, div, label {
        color: #f1f5f9;
    }
    strong, b {
        color: #ffffff !important;
    }
    code {
        background-color: #0f172a !important;
        color: #38bdf8 !important;
        padding: 2px 6px;
        border-radius: 4px;
    }
    /* 제목 색상 */
    h1, h2, h3, h4, h5 {
        color: #38bdf8 !important;
        font-weight: 700 !important;
    }
    /* 수식 (LaTeX / KaTeX) 글자 색상 흰색으로 강제 지정 */
    .katex, .katex * {
        color: #f8fafc !important;
        font-size: 1.08em;
    }
    /* 탭 스타일 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #1e293b !important;
        padding: 10px;
        border-radius: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        background-color: #0f172a !important;
        border-radius: 8px;
        color: #e2e8f0 !important;
        font-weight: 600;
        font-size: 16px;
        padding: 0 20px;
        border: 1px solid #475569 !important;
    }
    .stTabs [data-baseweb="tab"] p {
        color: #e2e8f0 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0284c7 !important;
        color: #ffffff !important;
        border: 1px solid #7dd3fc !important;
    }
    .stTabs [aria-selected="true"] p {
        color: #ffffff !important;
    }
    /* 버튼 스타일 */
    .stButton > button {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border: 1px solid #38bdf8 !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 10px 16px !important;
    }
    .stButton > button:hover {
        background-color: #0284c7 !important;
        color: #ffffff !important;
    }
    .stButton > button p {
        color: #f8fafc !important;
    }
    /* 테이블(표) 스타일 */
    table {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border-collapse: collapse !important;
        width: 100% !important;
    }
    th {
        background-color: #0f172a !important;
        color: #38bdf8 !important;
        border: 1px solid #475569 !important;
        padding: 12px !important;
        font-weight: 700 !important;
    }
    td {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border: 1px solid #334155 !important;
        padding: 12px !important;
    }
    /* 카드 & 박스 */
    .card {
        background-color: #1e293b;
        border: 1px solid #475569;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        color: #f8fafc;
    }
    .card p, .card li {
        color: #e2e8f0 !important;
    }
    .highlight-box {
        background-color: #0f172a;
        border-left: 5px solid #38bdf8;
        padding: 16px;
        border-radius: 6px;
        margin: 12px 0;
        color: #f8fafc;
    }
    .danger-box {
        background-color: #2c1215;
        border-left: 5px solid #f43f5e;
        padding: 16px;
        border-radius: 6px;
        margin: 12px 0;
        color: #ffe4e6;
    }
    .danger-box h4 {
        color: #fb7185 !important;
    }
    .safe-box {
        background-color: #0c2920;
        border-left: 5px solid #10b981;
        padding: 16px;
        border-radius: 6px;
        margin: 12px 0;
        color: #d1fae5;
    }
    .safe-box h3 {
        color: #34d399 !important;
    }
    /* 회로 라인 & 게이트 뱃지 */
    .circuit-line {
        font-family: 'Courier New', monospace;
        font-size: 20px;
        font-weight: bold;
        background-color: #0f172a;
        color: #38bdf8;
        padding: 14px 18px;
        border-radius: 8px;
        border: 1px solid #475569;
        margin: 6px 0;
        letter-spacing: 1px;
    }
    .gate-badge {
        display: inline-block;
        padding: 6px 14px;
        margin: 0 6px;
        border-radius: 6px;
        font-weight: bold;
        color: #ffffff !important;
    }
    .gate-h { background-color: #2563eb; }
    .gate-cnot { background-color: #7c3aed; }
    .gate-m { background-color: #dc2626; }
    .gate-empty { background-color: #334155; color: #e2e8f0 !important; }
</style>
""", unsafe_allow_html=True)

# 3. 헤더 영역
st.title("🔐 디피-헬만 키 교환의 양자적 붕괴와 차세대 보안 전략")
st.markdown("##### 고등학교 물리(전자기·양자) × 수학(디피-헬만) 융합 주제탐구 발표 | **진로 연계: 정보보안 · 인공지능(AI)**")
st.divider()

# 4. 4개 메인 탭 구성
tab1, tab2, tab3, tab4 = st.tabs([
    "1. 주제 선정 동기",
    "2. 디피-헬만 vs 양자 암호",
    "3. 양자 게이트 & 미니 IBM Composer",
    "4. 느낀점 및 후속 탐구"
])

# ==========================================
# TAB 1: 주제 선정 동기
# ==========================================
with tab1:
    st.header("1. 주제 선정 동기 및 탐구 흐름")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📘 1학기 수학 탐구</h3>
            <p><strong>디피-헬만(Diffie-Hellman) 키 교환</strong>의 원리를 탐구하며, 현대 인터넷 보안이 <strong>‘이산대수 문제’</strong>라는 수학적 난해함에 의존하고 있음을 확인했습니다.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>⚡ 문제 제기 (쇼어 알고리즘)</h3>
            <p>하지만 양자컴퓨터가 상용화되고 <strong>쇼어(Shor) 알고리즘</strong>이 적용된다면, 기존의 공개키 암호 체계가 순식간에 무너질 수 있다는 위협을 알게 되었습니다.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>⚛️ 물리(양자) 연계 & 실습</h3>
            <p>이에 <strong>‘어떻게 붕괴되며, 물리 법칙으로 어떻게 막아내는가?’</strong>를 탐구하고, <strong>IBM Quantum Composer</strong>로 직접 실습해 검증하고자 이 주제를 선정했습니다.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="highlight-box">
        <h4>🎯 탐구의 핵심 질문 (Key Questions)</h4>
        <ul>
            <li>고전 컴퓨터가 풀기 어려운 <strong>디피-헬만 키 교환(이산대수 문제)</strong>은 왜 양자컴퓨터 앞에서 무력화되는가?</li>
            <li>수학적 난제가 아닌 <strong>양자역학의 물리 법칙(중첩·얽힘·관측 붕괴)</strong>은 어떻게 도청을 원천 차단하는가?</li>
            <li>실제 양자컴퓨터(IBM QPU)는 현재 어느 수준의 오차(노이즈)를 가지며, 미래 보안(QKD·PQC)은 어떻게 대비해야 하는가?</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# TAB 2: 디피-헬만 vs 양자 암호 (순수 수식 버전)
# ==========================================
with tab2:
    st.header("2. 디피-헬만 키 교환(수식) vs 양자 암호(QKD) & PQC")
    st.subheader("① 1학기 수학 리마인드: 디피-헬만 키 교환의 수학적 원리")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card"><h4>Step 1. 공개 정보 정하기</h4></div>', unsafe_allow_html=True)
        st.write("앨리스(Alice)와 밥(Bob)이 큰 소수 $p$와 밑(생성원) $g$를 정해 공개합니다.")
        st.latex(r"p = 23, \quad g = 5")

        st.markdown('<div class="card"><h4>Step 3. 공개키 생성 및 교환</h4></div>', unsafe_allow_html=True)
        st.write("공개된 $(g, p)$에 각자의 비밀키를 거듭제곱한 뒤, $p$로 나눈 **나머지($\bmod p$)**를 상대방에게 전송합니다.")
        st.latex(r"A = g^a  mod p = 5^6  mod 23 = 15625  mod 23 = 8")
        st.latex(r"B = g^b  mod p = 5^{15}  mod 23 = 19")

    with c2:
        st.markdown('<div class="card"><h4>Step 2. 각자의 비밀키 선택</h4></div>', unsafe_allow_html=True)
        st.write("외부에 노출하지 않고 각자 자신만의 비밀키 $a, b$를 선택합니다.")
        st.latex(r"	ext{Alice: } a = 6, \qquad 	ext{Bob: } b = 15")

        st.markdown('<div class="card"><h4>Step 4. 최종 공통 비밀키 완성</h4></div>', unsafe_allow_html=True)
        st.write("상대에게 받은 값에 자신의 비밀키를 거듭제곱하고 $\bmod p$를 취하면 **동일한 키 $K=2$**가 완성됩니다.")
        st.latex(r"	ext{Alice: } K = B^a  mod p = 19^6  mod 23 = 2")
        st.latex(r"	ext{Bob: } K = A^b  mod p = 8^{15}  mod 23 = 2")

    st.markdown("""
    <div class="danger-box">
        <h4>💥 왜 안전한가? 그리고 쇼어 알고리즘은 어떻게 붕괴시키는가?</h4>
        <ul>
            <li><strong>고전 컴퓨터(안전한 이유):</strong> 도청자(Eve)가 공개된 <code>g, p, A, B</code>를 가로채더라도, <code>A = g<sup>a</sup> mod p</code>에서 비밀키 <code>a</code>를 역산하는 <strong>이산대수 문제</strong>는 자릿수가 커지면 수백만 년이 걸립니다.</li>
            <li><strong>양자컴퓨터(붕괴 원리):</strong> 쇼어 알고리즘은 <strong>양자 중첩</strong>으로 모든 경우의 수를 동시에 계산하고, <strong>양자 간섭</strong>으로 나머지 연산의 숨겨진 주기(패턴)만 증폭시켜 <code>a</code>를 다항 시간 내에 역산합니다.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("② 미래 보안을 지키는 두 축: QKD vs PQC")
    df_compare = pd.DataFrame({
        "구분": ["디피-헬만 (기존 공개키)", "QKD (양자 암호 통신, BB84)", "PQC (양자 내성 암호)"],
        "안전성 기반": ["수학적 난제 (이산대수 문제)", "양자역학 물리 법칙 (관측 붕괴·복제 불가)", "쇼어 알고리즘으로도 어려운 수학 문제 (격자 등)"],
        "양자컴퓨터 대응": ["❌ 붕괴 위험 (쇼어 알고리즘)", "✅ 물리적으로 도청 원천 탐지", "✅ 소프트웨어적으로 방어 가능"],
        "적용 특징": ["현재 인터넷 표준", "전용 광케이블·양자 장비 필요 (고비용)", "기존 PC·AI 서버에 SW 업데이트로 적용"]
    })
    st.table(df_compare)


# ==========================================
# TAB 3: 양자 게이트 & 미니 IBM Composer
# ==========================================
with tab3:
    st.header("3. 양자 게이트 이해 & 미니 IBM Quantum Composer 시뮬레이터")

    st.subheader("① 친구들을 위한 10초 비유: 오늘 쓸 양자 게이트 3가지")
    g1, g2, g3 = st.columns(3)
    with g1:
        st.markdown("""
        <div class="card">
            <h4><span class="gate-badge gate-h">H</span> 하다마드 게이트</h4>
            <p><strong>비유: "동전 튕기기"</strong><br>가만히 있던 동전(<code>0</code> 또는 <code>1</code>)을 튕겨서 공중에 빙글빙글 돌게 만듭니다. (<code>0</code>과 <code>1</code>이 반반 섞인 <strong>중첩</strong> 상태 생성)</p>
        </div>
        """, unsafe_allow_html=True)
    with g2:
        st.markdown("""
        <div class="card">
            <h4><span class="gate-badge gate-cnot">CNOT</span> 제어 NOT 게이트</h4>
            <p><strong>비유: "운명 공동체 묶기"</strong><br>첫 번째 동전이 앞면이면 두 번째도 앞면, 뒷면이면 뒷면이 되게 묶어버립니다. (<strong>양자 얽힘</strong> 생성)</p>
        </div>
        """, unsafe_allow_html=True)
    with g3:
        st.markdown("""
        <div class="card">
            <h4><span class="gate-badge gate-m">M</span> 측정 게이트</h4>
            <p><strong>비유: "손으로 덮어 확인하기"</strong><br>돌던 동전을 손으로 잡아 결과를 확정합니다. 한 번 확인하면 <strong>중첩 상태가 즉시 붕괴</strong>됩니다.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("② 인터랙티브 미니 IBM Quantum Composer")
    st.write("아래 **프리셋 버튼**을 눌러 IBM Quantum Composer에서 진행한 2가지 핵심 실험 결과를 직접 확인해 보세요.")

    if "exp_mode" not in st.session_state:
        st.session_state.exp_mode = "A_sim"

    b1, b2, b3, b4 = st.columns(4)
    if b1.button("🧪 실험 A: 벨 상태 (시뮬레이터)", use_container_width=True):
        st.session_state.exp_mode = "A_sim"
    if b2.button("⚡ 실험 A: 실제 QPU (노이즈 포함)", use_container_width=True):
        st.session_state.exp_mode = "A_qpu"
    if b3.button("🛡️ 실험 B: BB84 정상 (도청 없음)", use_container_width=True):
        st.session_state.exp_mode = "B_safe"
    if b4.button("🚨 실험 B: BB84 도청 (Eve 개입)", use_container_width=True):
        st.session_state.exp_mode = "B_eve"

    mode = st.session_state.exp_mode

    if mode == "A_sim":
        st.info("**[실험 A - 이상적인 시뮬레이터]** `H`로 중첩을 만들고 `CNOT`으로 얽힘을 만든 결과입니다. 이론상 `00`과 `11`만 정확히 50%씩 측정됩니다.")
        st.markdown('<div class="circuit-line">q[0] : ── <span class="gate-badge gate-h">H</span> ── <span class="gate-badge gate-cnot">●</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        st.markdown('<div class="circuit-line">q[1] : ── <span class="gate-badge gate-empty">─</span> ── <span class="gate-badge gate-cnot">⊕</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        chart_data = pd.DataFrame({"측정 결과": ["00", "01", "10", "11"], "확률 (%)": [50.0, 0.0, 0.0, 50.0]}).set_index("측정 결과")
        st.bar_chart(chart_data, color="#38bdf8")

    elif mode == "A_qpu":
        st.warning("**[실험 A - 실제 양자컴퓨터(QPU) 실행 예시]** 환경 노이즈와 게이트 오차 때문에, 이론상 0%여야 할 `01`과 `10` 상태가 소량 섞여 나옵니다.")
        st.markdown('<div class="circuit-line">q[0] : ── <span class="gate-badge gate-h">H</span> ── <span class="gate-badge gate-cnot">●</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        st.markdown('<div class="circuit-line">q[1] : ── <span class="gate-badge gate-empty">─</span> ── <span class="gate-badge gate-cnot">⊕</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        chart_data = pd.DataFrame({"측정 결과": ["00", "01", "10", "11"], "확률 (%)": [46.2, 3.5, 4.1, 46.2]}).set_index("측정 결과")
        st.bar_chart(chart_data, color="#f59e0b")

    elif mode == "B_safe":
        st.success("**[실험 B - BB84 정상 통신]** 송신자(Alice)가 `H`로 변환한 큐비트를 수신자(Bob)가 같은 `H`로 복원하면, 오차 없이 `0`이 100% 나옵니다.")
        st.markdown('<div class="circuit-line">q[0] : ── <span class="gate-badge gate-h">H (Alice)</span> ── <span class="gate-badge gate-empty">안전한 전송</span> ── <span class="gate-badge gate-h">H (Bob)</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        chart_data = pd.DataFrame({"측정 결과": ["0", "1"], "확률 (%)": [100.0, 0.0]}).set_index("측정 결과")
        st.bar_chart(chart_data, color="#10b981")

    elif mode == "B_eve":
        st.error("**[실험 B - BB84 도청 발생!]** 중간에 도청자(Eve)가 `M(측정)` 게이트를 끼워 넣으면 양자 상태가 붕괴되어, Bob의 결과가 `0`과 `1` 반반으로 망가집니다. (오차율 50% → 도청 즉시 발각!)")
        st.markdown('<div class="circuit-line">q[0] : ── <span class="gate-badge gate-h">H (Alice)</span> ── <span class="gate-badge gate-m">M (Eve 도청!)</span> ── <span class="gate-badge gate-h">H (Bob)</span> ── <span class="gate-badge gate-m">M</span> ──</div>', unsafe_allow_html=True)
        chart_data = pd.DataFrame({"측정 결과": ["0", "1"], "확률 (%)": [50.0, 50.0]}).set_index("측정 결과")
        st.bar_chart(chart_data, color="#f43f5e")


# ==========================================
# TAB 4: 느낀점 및 후속 탐구
# ==========================================
with tab4:
    st.header("4. 느낀점 및 후속 탐구 계획")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="safe-box">
            <h3>💡 이번 탐구를 통해 느낀 점</h3>
            <ul>
                <li><strong>수학과 물리의 융합:</strong> 1학기 수학에서 배운 디피-헬만 수식이 단순한 계산이 아니라 현대 보안을 지탱하는 기둥이며, 물리학의 양자역학 원리가 이를 깨뜨리기도 하고 다시 지켜내기도 한다는 점이 인상 깊었습니다.</li>
                <li><strong>직접 실험의 가치:</strong> IBM Quantum Composer로 시뮬레이터와 실제 QPU를 비교해 보며, 현재의 양자컴퓨터는 아직 노이즈(오차) 극복이 큰 과제라는 현실을 데이터로 체감했습니다.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="highlight-box">
            <h3>🚀 향후 후속 탐구 및 진로 연계 (보안 · AI)</h3>
            <ul>
                <li><strong>'선 수집 후 해독' 위협 대응:</strong> 지금 당장 양자컴퓨터가 완벽하지 않더라도, 현재 암호화된 데이터를 저장해 두었다가 미래에 해독하는 위협에 대비해야 합니다.</li>
                <li><strong>PQC(양자 내성 암호) 심화 탐구:</strong> 물리적 장비가 필요한 QKD와 함께, 기존 서버·AI 모델 통신에 바로 적용할 수 있는 <strong>격자 기반 암호</strong> 등 PQC 표준 알고리즘을 Python으로 직접 구현해 보고 싶습니다.</li>
                <li><strong>AI × 양자 보안:</strong> 향후 인공지능이 대규모 데이터를 학습할 때 안전한 분산 통신 환경을 구축하는 <strong>하이브리드 보안(QKD + PQC)</strong> 분야로 진로를 넓혀가고 싶습니다.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
