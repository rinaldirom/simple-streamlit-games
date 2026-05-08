import streamlit as st

st.set_page_config(page_title="EZGames", page_icon="🎮", layout="centered")

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0d1b2a 0%, #1b2a4a 50%, #0d1b2a 100%);
    }
    h1 {
        color: #64b0ff !important;
        text-align: center;
        font-size: 3.2rem !important;
        letter-spacing: 4px;
        text-shadow: 0 0 30px rgba(100, 176, 255, 0.6);
    }
    .tagline {
        text-align: center;
        color: #6a9fd8;
        font-size: 1.15rem;
        margin-top: -0.6rem;
        margin-bottom: 2rem;
    }
    .game-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(100, 160, 255, 0.25);
        border-radius: 20px;
        padding: 2rem 1.5rem 1.2rem 1.5rem;
        text-align: center;
        margin-bottom: 0.6rem;
        min-height: 200px;
    }
    .game-icon { font-size: 3.8rem; line-height: 1.2; }
    .game-title {
        color: #a8c8ff;
        font-size: 1.35rem;
        font-weight: 700;
        margin: 0.6rem 0 0.4rem 0;
    }
    .game-desc { color: #6a9fd8; font-size: 0.9rem; line-height: 1.5; }
    .stButton > button,
    [data-testid="stPageLink"] a {
        background: linear-gradient(135deg, #1a5fa8 0%, #2a7fd4 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(42, 127, 212, 0.4) !important;
        transition: all 0.2s ease !important;
        text-decoration: none !important;
        display: block;
        text-align: center;
        padding: 0.6rem 1rem !important;
    }
    .stButton > button:hover,
    [data-testid="stPageLink"] a:hover {
        background: linear-gradient(135deg, #2a7fd4 0%, #3a9fe4 100%) !important;
        box-shadow: 0 6px 20px rgba(42, 127, 212, 0.6) !important;
        transform: translateY(-2px);
        color: white !important;
    }
    [data-testid="stSidebarNav"] { display: none; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(100, 160, 255, 0.2) !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🎮 EZGames</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='tagline'>Your go-to destination for quick, fun browser games</p>",
    unsafe_allow_html=True,
)
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<h3 style='text-align:center; color:#a8c8ff; margin-bottom:1.5rem;'>Choose a Game</h3>",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class='game-card'>
        <div class='game-icon'>🎯</div>
        <div class='game-title'>Guessing Game</div>
        <div class='game-desc'>Crack the secret number within 10 tries.
        Get higher / lower hints to guide your way!</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/1_Guessing_Game.py", label="▶  Play Now", use_container_width=True)

with col2:
    st.markdown("""
    <div class='game-card'>
        <div class='game-icon'>⭕</div>
        <div class='game-title'>Tic-Tac-Toe</div>
        <div class='game-desc'>The classic X vs O showdown.
        Challenge a friend in this timeless strategy game!</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/2_Tic_Tac_Toe.py", label="▶  Play Now", use_container_width=True)

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#3a5a8a; font-size:0.8rem;'>More games coming soon…</p>",
    unsafe_allow_html=True,
)
