import streamlit as st
import random

st.set_page_config(page_title="Guessing Game | EZGames", page_icon="🎯", layout="centered")

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0d1b2a 0%, #1b2a4a 50%, #0d1b2a 100%);
    }
    h1 {
        color: #64b0ff !important;
        text-align: center;
        font-size: 2.4rem !important;
        letter-spacing: 2px;
        text-shadow: 0 0 20px rgba(100, 176, 255, 0.5);
    }
    h3 { color: #a8c8ff !important; }
    p, .stMarkdown { color: #cce0ff; }
    .stNumberInput input {
        background-color: rgba(13, 27, 60, 0.8) !important;
        border: 2px solid #3a78c9 !important;
        border-radius: 10px !important;
        color: #ffffff !important;
        font-size: 1.2rem !important;
        text-align: center;
    }
    .stNumberInput input:focus {
        border-color: #64b0ff !important;
        box-shadow: 0 0 0 3px rgba(100, 176, 255, 0.2) !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #1a5fa8 0%, #2a7fd4 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 2.5rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 1px;
        transition: all 0.2s ease !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(42, 127, 212, 0.4) !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #2a7fd4 0%, #3a9fe4 100%) !important;
        box-shadow: 0 6px 20px rgba(42, 127, 212, 0.6) !important;
        transform: translateY(-1px);
    }
    .attempt-bar-bg {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 999px;
        height: 12px;
        margin: 0.5rem 0 1rem 0;
        overflow: hidden;
    }
    .attempt-bar-fill { height: 12px; border-radius: 999px; transition: width 0.4s ease; }
    .hint-higher {
        background: rgba(30, 90, 200, 0.25);
        border-left: 4px solid #4a9eff;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #a8d0ff;
        font-size: 1.05rem;
        margin-top: 1rem;
    }
    .hint-lower {
        background: rgba(100, 50, 200, 0.25);
        border-left: 4px solid #a070ff;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #d0b0ff;
        font-size: 1.05rem;
        margin-top: 1rem;
    }
    .hint-win {
        background: rgba(20, 160, 100, 0.25);
        border-left: 4px solid #40d090;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #80ffcc;
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 1rem;
        text-align: center;
    }
    .hint-lose {
        background: rgba(200, 50, 50, 0.25);
        border-left: 4px solid #ff6060;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #ffaaaa;
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 1rem;
        text-align: center;
    }
    .history-pill {
        display: inline-block;
        background: rgba(42, 127, 212, 0.2);
        border: 1px solid rgba(100, 176, 255, 0.3);
        border-radius: 999px;
        padding: 0.2rem 0.8rem;
        margin: 0.2rem;
        color: #a8c8ff;
        font-size: 0.85rem;
    }
    [data-testid="stSidebarNav"] { display: none; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(100, 160, 255, 0.2) !important; }
</style>
""", unsafe_allow_html=True)

MAX_ATTEMPTS = 10

def init_state(low: int, high: int):
    st.session_state.secret = random.randint(low, high)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.hint = ""
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.low = low
    st.session_state.high = high

if "secret" not in st.session_state:
    init_state(1, 100)

# ── Navigation ────────────────────────────────────────────────────────────────
st.page_link("app.py", label="← Back to EZGames", use_container_width=False)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>🎯 Guessing Game</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#6a9fd8; margin-top:-0.5rem;'>"
    "Can you crack the secret number?</p>",
    unsafe_allow_html=True,
)
st.markdown("<hr>", unsafe_allow_html=True)

# ── Settings ──────────────────────────────────────────────────────────────────
with st.expander("⚙️  Game Settings — set range & start a new game", expanded=False):
    col1, col2 = st.columns(2)
    with col1:
        new_low = st.number_input("Range minimum", value=1, step=1)
    with col2:
        new_high = st.number_input("Range maximum", value=100, step=1)
    if st.button("🔄  New Game"):
        if new_low >= new_high:
            st.error("Minimum must be less than maximum.")
        else:
            init_state(int(new_low), int(new_high))
            st.rerun()

# ── Game board ────────────────────────────────────────────────────────────────
low = st.session_state.low
high = st.session_state.high
attempts = st.session_state.attempts

st.markdown(
    f"<h3 style='text-align:center;'>Guess a number between "
    f"<span style='color:#64b0ff'>{low}</span> and "
    f"<span style='color:#64b0ff'>{high}</span></h3>",
    unsafe_allow_html=True,
)

remaining = MAX_ATTEMPTS - attempts
bar_pct = attempts / MAX_ATTEMPTS * 100
bar_color = "#2a7fd4" if bar_pct < 40 else ("#e0a020" if bar_pct < 70 else "#e04040")

st.markdown(
    f"<p style='text-align:center; font-size:0.95rem;'>"
    f"Attempts: <b style='color:#64b0ff'>{attempts}</b> / {MAX_ATTEMPTS} &nbsp;|&nbsp; "
    f"Remaining: <b style='color:#64b0ff'>{remaining}</b></p>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<div class='attempt-bar-bg'>"
    f"<div class='attempt-bar-fill' style='width:{bar_pct}%; background:{bar_color};'></div>"
    f"</div>",
    unsafe_allow_html=True,
)

if not st.session_state.game_over:
    guess = st.number_input(
        "Your guess",
        min_value=low,
        max_value=high,
        step=1,
        key="guess_input",
        label_visibility="collapsed",
    )
    if st.button("Submit Guess 🚀"):
        st.session_state.attempts += 1
        st.session_state.history.append(guess)
        if guess == st.session_state.secret:
            st.session_state.hint = "win"
            st.session_state.game_over = True
            st.session_state.won = True
        elif st.session_state.attempts >= MAX_ATTEMPTS:
            st.session_state.hint = "lose"
            st.session_state.game_over = True
        elif guess < st.session_state.secret:
            st.session_state.hint = "higher"
        else:
            st.session_state.hint = "lower"
        st.rerun()

hint = st.session_state.hint
if hint == "higher":
    st.markdown("<div class='hint-higher'>📈 Go <b>HIGHER</b> — your guess was too low!</div>", unsafe_allow_html=True)
elif hint == "lower":
    st.markdown("<div class='hint-lower'>📉 Go <b>LOWER</b> — your guess was too high!</div>", unsafe_allow_html=True)
elif hint == "win":
    st.markdown(
        f"<div class='hint-win'>🎉 Correct! You guessed <b>{st.session_state.secret}</b> "
        f"in <b>{st.session_state.attempts}</b> attempt(s)! Well done!</div>",
        unsafe_allow_html=True,
    )
elif hint == "lose":
    st.markdown(
        f"<div class='hint-lose'>💀 Out of attempts! The secret number was "
        f"<b>{st.session_state.secret}</b>. Better luck next time!</div>",
        unsafe_allow_html=True,
    )

if st.session_state.history:
    st.markdown("<p style='margin-bottom:0.3rem; color:#6a9fd8;'>📋 Guess history:</p>", unsafe_allow_html=True)
    pills = "".join(
        f"<span class='history-pill'>#{i+1} → {g}</span>"
        for i, g in enumerate(st.session_state.history)
    )
    st.markdown(f"<div>{pills}</div>", unsafe_allow_html=True)

if st.session_state.game_over:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔁  Play Again"):
        init_state(low, high)
        st.rerun()
