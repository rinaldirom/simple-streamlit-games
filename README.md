# 🎮 EZGames — Simple Streamlit Games

A collection of lightweight browser games built with [Streamlit](https://streamlit.io/), styled with a dark blue theme. The app opens on a welcome screen where players can pick a game to play.

## Games

| Game | Description |
|---|---|
| 🎯 **Guessing Game** | Guess a randomly generated number within a configurable range. Get higher/lower hints each turn. 10 attempts max. |
| ⭕ **Tic-Tac-Toe** | Classic two-player X vs O on a 3×3 grid. Tracks wins, losses, and draws across rounds. |

## Project Structure

```
app.py                  # Welcome screen / game selector
pages/
  1_Guessing_Game.py    # Number guessing game
  2_Tic_Tac_Toe.py      # Tic-tac-toe game
```

## Getting Started

**Install dependencies**
```bash
pip install streamlit
```

**Run the app**
```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Features

- Welcome screen with game selection cards
- Consistent dark blue UI theme across all pages
- In-game navigation back to the home screen
- `st.session_state` used throughout for persistent game state

## Requirements

- Python 3.8+
- Streamlit 1.31+
