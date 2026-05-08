import streamlit as st

st.set_page_config(page_title="Tic-Tac-Toe | EZGames", page_icon="⭕", layout="centered")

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
    p, .stMarkdown { color: #cce0ff; }

    /* Score cards */
    .score-board {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin: 1rem 0 1.5rem 0;
    }
    .score-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(100, 160, 255, 0.25);
        border-radius: 12px;
        padding: 0.6rem 1.4rem;
        text-align: center;
        min-width: 80px;
    }
    .score-label { color: #6a9fd8; font-size: 0.8rem; letter-spacing: 1px; text-transform: uppercase; }
    .score-value { color: #64b0ff; font-size: 1.8rem; font-weight: 700; line-height: 1.2; }

    /* Turn indicator */
    .turn-x {
        background: rgba(30, 100, 220, 0.2);
        border: 1px solid rgba(100, 160, 255, 0.4);
        border-radius: 10px;
        padding: 0.6rem 1rem;
        text-align: center;
        color: #a8d0ff;
        font-size: 1rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .turn-o {
        background: rgba(180, 80, 220, 0.2);
        border: 1px solid rgba(200, 120, 255, 0.4);
        border-radius: 10px;
        padding: 0.6rem 1rem;
        text-align: center;
        color: #e0b0ff;
        font-size: 1rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .result-win {
        background: rgba(20, 160, 100, 0.2);
        border: 1px solid #40d090;
        border-radius: 10px;
        padding: 0.8rem 1rem;
        text-align: center;
        color: #80ffcc;
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .result-draw {
        background: rgba(200, 160, 30, 0.2);
        border: 1px solid #d4a030;
        border-radius: 10px;
        padding: 0.8rem 1rem;
        text-align: center;
        color: #ffe090;
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }

    /* Board buttons */
    .stButton > button {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 2px solid rgba(100, 160, 255, 0.3) !important;
        border-radius: 10px !important;
        font-size: 2.4rem !important;
        font-weight: 700 !important;
        height: 90px !important;
        width: 100% !important;
        color: white !important;
        transition: background 0.15s ease !important;
        padding: 0 !important;
    }
    .stButton > button:hover {
        background: rgba(100, 160, 255, 0.1) !important;
        border-color: #64b0ff !important;
    }

    /* Action buttons (reset / play again / back) override */
    .action-btn button {
        background: linear-gradient(135deg, #1a5fa8 0%, #2a7fd4 100%) !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        height: auto !important;
        box-shadow: 0 4px 15px rgba(42, 127, 212, 0.4) !important;
    }
    .action-btn button:hover {
        background: linear-gradient(135deg, #2a7fd4 0%, #3a9fe4 100%) !important;
        transform: translateY(-1px);
    }

    [data-testid="stSidebarNav"] { display: none; }
    #MainMenu, footer, header { visibility: hidden; }
    hr { border-color: rgba(100, 160, 255, 0.2) !important; }
</style>
""", unsafe_allow_html=True)

# ── Win combinations ──────────────────────────────────────────────────────────
WINS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

def check_winner(board):
    for a, b, c in WINS:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], (a, b, c)
    return None, None

def init_game():
    st.session_state.board = [""] * 9
    st.session_state.current = "X"
    st.session_state.winner = None
    st.session_state.win_line = None
    st.session_state.draw = False

if "board" not in st.session_state:
    init_game()
    st.session_state.score = {"X": 0, "O": 0, "Draw": 0}

def make_move(idx):
    board = st.session_state.board
    if board[idx] or st.session_state.winner or st.session_state.draw:
        return
    board[idx] = st.session_state.current
    winner, win_line = check_winner(board)
    if winner:
        st.session_state.winner = winner
        st.session_state.win_line = win_line
        st.session_state.score[winner] += 1
    elif all(board):
        st.session_state.draw = True
        st.session_state.score["Draw"] += 1
    else:
        st.session_state.current = "O" if st.session_state.current == "X" else "X"
    st.rerun()

# ── Navigation ────────────────────────────────────────────────────────────────
st.page_link("app.py", label="← Back to EZGames", use_container_width=False)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>❌ Tic-Tac-Toe ⭕</h1>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# ── Score board ───────────────────────────────────────────────────────────────
s = st.session_state.score
st.markdown(f"""
<div class='score-board'>
    <div class='score-card'>
        <div class='score-label'>❌ Player X</div>
        <div class='score-value'>{s['X']}</div>
    </div>
    <div class='score-card'>
        <div class='score-label'>🤝 Draws</div>
        <div class='score-value'>{s['Draw']}</div>
    </div>
    <div class='score-card'>
        <div class='score-label'>⭕ Player O</div>
        <div class='score-value'>{s['O']}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Status indicator ──────────────────────────────────────────────────────────
if st.session_state.winner:
    icon = "❌" if st.session_state.winner == "X" else "⭕"
    st.markdown(
        f"<div class='result-win'>🎉 {icon} Player {st.session_state.winner} wins!</div>",
        unsafe_allow_html=True,
    )
elif st.session_state.draw:
    st.markdown("<div class='result-draw'>🤝 It's a draw!</div>", unsafe_allow_html=True)
else:
    css_class = "turn-x" if st.session_state.current == "X" else "turn-o"
    icon = "❌" if st.session_state.current == "X" else "⭕"
    st.markdown(
        f"<div class='{css_class}'>{icon} Player {st.session_state.current}'s turn</div>",
        unsafe_allow_html=True,
    )

# ── Board ─────────────────────────────────────────────────────────────────────
board = st.session_state.board
win_line = st.session_state.win_line or []

CELL_ICONS = {"X": "❌", "O": "⭕", "": "　"}

for row in range(3):
    cols = st.columns(3, gap="small")
    for col in range(3):
        idx = row * 3 + col
        cell = board[idx]
        label = CELL_ICONS[cell]
        with cols[col]:
            if st.button(label, key=f"cell_{idx}", use_container_width=True):
                make_move(idx)

# ── Action buttons ────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
btn_col1, btn_col2 = st.columns(2, gap="medium")

with btn_col1:
    st.markdown("<div class='action-btn'>", unsafe_allow_html=True)
    if st.button("🔁  New Round", use_container_width=True):
        init_game()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with btn_col2:
    st.markdown("<div class='action-btn'>", unsafe_allow_html=True)
    if st.button("🗑️  Reset Scores", use_container_width=True):
        init_game()
        st.session_state.score = {"X": 0, "O": 0, "Draw": 0}
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
