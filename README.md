# ✦ Atelier RPS: Rock Paper Scissors

A Rock Paper Scissors game in Python with two ways to play: a terminal (CLI) version and a styled web app built with **Streamlit**. Both share the same game logic.

**🔗 Live Demo:** [YOUR-STREAMLIT-APP-LINK](https://your-app-name.streamlit.app)

![Home screen](screenshots/home.png)

---

## Features

- **Two modes:** play in the terminal (`main.py`) or in the browser (`app.py`)
- **Score tracking:** wins, losses and draws for the session
- **Win streaks:** current streak and best streak
- **Match history:** recent rounds are listed with the result
- **Session standing:** shows who is leading ("Player Leads", "House Leads", "Evenly Matched")
- **Random move:** one-click "Play Random Move" button
- **Reset tally:** start a fresh session any time
- **Custom UI:** editorial-style design with custom CSS and inline SVG icons for rock, paper and scissors
- **Input validation:** the CLI handles invalid input and lets you quit with `q`

## Tech Stack

| Part | Tools |
|------|-------|
| Language | Python 3 |
| Web UI | Streamlit, custom CSS, inline SVG |
| Game logic | Python standard library (`random`) |

## Project Structure

```
rock-paper-scissors/
├── main.py            # Game logic (get_winner) + CLI version
├── app.py             # Streamlit web app (imports get_winner from main.py)
├── requirements.txt   # Dependencies
├── screenshots/       # README images
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/rock-paper-scissors.git
cd rock-paper-scissors

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the web app

```bash
streamlit run app.py
```

It opens at `http://localhost:8501`.

### Run the CLI version

```bash
python main.py
```

Type `rock`, `paper` or `scissors` to play, and `q` to quit. Your final score is printed when you exit.

## How It Works

The rules are in one function, `get_winner(player, computer)` in `main.py`. It returns `"win"`, `"lose"` or `"draw"` for the player.

| Player | Beats |
|--------|-------|
| Rock | Scissors |
| Paper | Rock |
| Scissors | Paper |

Same move on both sides is a draw.

- **CLI:** a `while` loop reads input, validates it, picks the computer's move with `random.choice`, and updates the tally.
- **Web app:** `app.py` imports `get_winner` from `main.py`, so the logic is written once and reused. Scores, streaks and history are stored in `st.session_state`, which keeps them across button clicks.

## What I Learned

- Separating game logic from the user interface so both CLI and web versions can reuse it
- Managing app state in Streamlit with `st.session_state`
- Styling a Streamlit app with custom CSS and inline SVG
- Structuring a project and writing a clear README for GitHub

## Future Improvements

- [ ] Best-of-3 / best-of-5 match mode
- [ ] Difficulty levels (computer that learns the player's patterns)
- [ ] Add Rock-Paper-Scissors-Lizard-Spock
- [ ] Unit tests for `get_winner` using `pytest`
- [ ] Save high scores to a file

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**ANNAS ANSARI**
BSc AI student, SIWS College, Mumbai

- GitHub: [annasansari634-star](https://github.com/annasansari634-star)
- LinkedIn: [linkedin.com/in/ansari-annas-47a623448](https://www.linkedin.com/in/ansari-annas-47a623448/)
