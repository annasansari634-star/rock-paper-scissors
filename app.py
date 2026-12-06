import random
import streamlit as st

try:
    from main import get_winner
except ImportError:

    def get_winner(player, computer):
        """Return 'win', 'lose' or 'draw' for the player."""
        if player == computer:
            return "draw"
        elif player == "rock" and computer == "scissors":
            return "win"
        elif player == "paper" and computer == "rock":
            return "win"
        elif player == "scissors" and computer == "paper":
            return "win"
        else:
            return "lose"


CHOICES = ("rock", "paper", "scissors")

CHOICE_SVGS = {
    "rock": """
        <svg viewBox="0 0 80 80" width="64" height="64" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
            <path d="M22 54 L14 40 L20 23 L38 15 L57 20 L66 36 L59 56 L38 62 Z"/>
            <path d="M20 23 L35 32 L57 20"/>
            <path d="M35 32 L38 62"/>
            <path d="M14 40 L35 32"/>
            <path d="M59 56 L47 41 L66 36"/>
        </svg>
    """,
    "paper": """
        <svg viewBox="0 0 80 80" width="64" height="64" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
            <path d="M22 14 H48 L58 24 V66 H22 Z"/>
            <path d="M48 14 V24 H58"/>
            <line x1="30" y1="35" x2="50" y2="35"/>
            <line x1="30" y1="44" x2="50" y2="44"/>
            <line x1="30" y1="53" x2="43" y2="53"/>
        </svg>
    """,
    "scissors": """
        <svg viewBox="0 0 80 80" width="64" height="64" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="25" cy="54" r="8"/>
            <circle cx="55" cy="54" r="8"/>
            <line x1="30" y1="48" x2="52" y2="16"/>
            <line x1="50" y1="48" x2="28" y2="16"/>
            <circle cx="40" cy="34" r="1.8" fill="currentColor"/>
        </svg>
    """,
    "idle": """
        <svg viewBox="0 0 120 80" width="96" height="64" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="60" cy="40" r="28" stroke-dasharray="2 4"/>
            <path d="M60 18 L66 34 L82 40 L66 46 L60 62 L54 46 L38 40 L54 34 Z"/>
        </svg>
    """,
}

BOTANICAL_ARCH_SVG = """
<svg viewBox="0 0 120 140" width="92" height="108" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M60 128 C60 95, 58 68, 42 42" stroke="#D9D3C7" stroke-width="1.2"/>
    <path d="M60 128 C62 100, 68 78, 82 56" stroke="#D9D3C7" stroke-width="1.2"/>
    <path d="M56 85 C46 76, 36 74, 28 76" stroke="#D9D3C7" stroke-width="1.1"/>
    <circle cx="42" cy="40" r="8" fill="#EFECE6" fill-opacity="0.92"/>
    <circle cx="34" cy="48" r="5.5" fill="#D8D1C5" fill-opacity="0.9"/>
    <circle cx="51" cy="46" r="5" fill="#F5F3EE" fill-opacity="0.92"/>
    <circle cx="82" cy="54" r="7" fill="#EFECE6" fill-opacity="0.92"/>
    <circle cx="74" cy="61" r="4.5" fill="#D8D1C5" fill-opacity="0.9"/>
    <circle cx="28" cy="76" r="5.5" fill="#EFECE6" fill-opacity="0.9"/>
    <circle cx="60" cy="27" r="4.5" fill="#B59F84"/>
</svg>
"""


def init_state():
    """Initialize session state counters and match history."""
    defaults = {
        "wins": 0,
        "losses": 0,
        "draws": 0,
        "history": [],
        "last_round": None,
        "streak": 0,
        "best_streak": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def play_round(player_choice):
    """Execute one round using get_winner() and update session tallies."""
    computer_choice = random.choice(CHOICES)
    result = get_winner(player_choice, computer_choice)

    if result == "win":
        st.session_state.wins += 1
        st.session_state.streak += 1
        st.session_state.best_streak = max(
            st.session_state.best_streak, st.session_state.streak
        )
    elif result == "lose":
        st.session_state.losses += 1
        st.session_state.streak = 0
    else:
        st.session_state.draws += 1

    round_no = (
        st.session_state.wins + st.session_state.losses + st.session_state.draws
    )
    entry = {
        "round": round_no,
        "player": player_choice,
        "computer": computer_choice,
        "result": result,
    }
    st.session_state.last_round = entry
    st.session_state.history.insert(0, entry)


def play_random_round():
    """Play one round with a randomly selected player choice."""
    play_round(random.choice(CHOICES))


def reset_session():
    """Reset all score counters and match history."""
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.draws = 0
    st.session_state.history = []
    st.session_state.last_round = None
    st.session_state.streak = 0
    st.session_state.best_streak = 0


def inject_luxury_css():
    """Inject editorial typography, palette, and section styles inspired by the reference design."""
    st.html(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Alex+Brush&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@300;400;500;600&display=swap');

        :root {
            --obsidian: #181817;
            --ivory: #F5F3EE;
            --charcoal: #22211F;
            --charcoal-deep: #191816;
            --greige: #B9B6AF;
            --espresso: #322E27;
            --espresso-card: #27241E;
            --bronze: #8B7254;
            --bronze-hover: #745E44;
            --cream: #F3F0EA;
            --ink: #1E1D1B;
            --muted-light: #C6C0B5;
            --muted-dark: #43403A;
        }

        /* Reset Streamlit chrome & outer spacing */
        #MainMenu, header[data-testid="stHeader"], footer, div[data-testid="stToolbar"] {
            display: none !important;
        }

        .stApp {
            background-color: var(--charcoal);
            font-family: 'Montserrat', sans-serif;
            color: var(--cream);
        }

        section.main > div.block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }

        div[data-testid="stAppViewBlockContainer"] {
            padding: 0 !important;
            max-width: 100% !important;
        }

        /* Top announcement bar */
        .announcement-bar {
            background-color: var(--obsidian);
            color: #EAE6DF;
            text-align: center;
            padding: 0.62rem 1rem;
            font-family: 'Montserrat', sans-serif;
            font-size: 0.62rem;
            font-weight: 500;
            letter-spacing: 0.24em;
            text-transform: uppercase;
            border-bottom: 1px solid rgba(255,255,255,0.06);
        }

        /* Ivory navigation bar */
        .editorial-nav {
            background-color: var(--ivory);
            color: var(--ink);
            padding: 1.35rem 6vw;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-bottom: 1px solid rgba(30,29,27,0.08);
        }

        .brand-mark {
            font-family: 'Cormorant Garamond', serif;
            font-size: 2rem;
            font-weight: 500;
            letter-spacing: -0.02em;
            color: var(--ink);
            line-height: 1;
        }

        .nav-right {
            display: flex;
            align-items: center;
            gap: 2.1rem;
        }

        .nav-links {
            display: flex;
            gap: 1.9rem;
            font-family: 'Montserrat', sans-serif;
            font-size: 0.64rem;
            font-weight: 500;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: var(--ink);
        }

        .nav-links a {
            color: var(--ink);
            text-decoration: none;
            transition: color 0.2s ease;
        }

        .nav-links a:hover {
            color: var(--bronze);
        }

        .nav-icons {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            color: var(--ink);
            opacity: 0.8;
        }

        /* Band 1: Dark Charcoal Hero */
        .st-key-hero_band {
            background-color: var(--charcoal) !important;
            padding: 3.4rem 6vw 3.8rem 6vw !important;
            position: relative;
        }

        .duel-frame {
            background-color: var(--charcoal-deep);
            border: 1px solid rgba(168, 151, 130, 0.22);
            padding: 2.3rem 2rem 2.7rem 2rem;
            position: relative;
            min-height: 360px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .duel-eyebrow {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.62rem;
            font-weight: 500;
            letter-spacing: 0.26em;
            text-transform: uppercase;
            color: #A89782;
            margin-bottom: 1.2rem;
        }

        .duel-stage {
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            align-items: center;
            gap: 1rem;
            margin: 1rem 0 1.4rem 0;
        }

        .duel-side {
            text-align: center;
            padding: 1.15rem 0.75rem;
            border: 1px solid rgba(243, 240, 234, 0.1);
            background: rgba(255, 255, 255, 0.015);
        }

        .duel-side-label {
            font-size: 0.58rem;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: #A89782;
            margin-bottom: 0.65rem;
        }

        .duel-icon {
            color: var(--cream);
            display: flex;
            justify-content: center;
            margin: 0.35rem 0 0.5rem 0;
        }

        .duel-choice-name {
            font-family: 'Cormorant Garamond', serif;
            font-size: 1.45rem;
            font-weight: 500;
            text-transform: capitalize;
            color: var(--cream);
        }

        .duel-vs {
            font-family: 'Cormorant Garamond', serif;
            font-style: italic;
            font-size: 1.25rem;
            color: var(--bronze);
        }

        .outcome-badge {
            text-align: center;
            padding: 0.75rem 1rem;
            border-top: 1px solid rgba(243, 240, 234, 0.12);
            border-bottom: 1px solid rgba(243, 240, 234, 0.12);
            font-family: 'Montserrat', sans-serif;
            font-size: 0.7rem;
            letter-spacing: 0.24em;
            text-transform: uppercase;
        }

        .outcome-win {
            color: #D7C29E;
            border-color: rgba(139, 114, 84, 0.55);
        }

        .outcome-lose {
            color: #D49B94;
            border-color: rgba(190, 118, 108, 0.45);
        }

        .outcome-draw {
            color: #C8C4BC;
            border-color: rgba(200, 196, 188, 0.35);
        }

        .script-tagline {
            font-family: 'Alex Brush', cursive;
            font-size: 1.55rem;
            color: #EFECE5;
            margin-top: 1.1rem;
            line-height: 1.2;
            letter-spacing: 0.01em;
        }

        .hero-copy-wrap {
            padding: 1.1rem 0 0.6rem 1.2rem;
        }

        .hero-headline {
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(2.35rem, 3.6vw, 3.35rem);
            font-weight: 400;
            line-height: 1.09;
            color: #F6F3EC;
            margin: 0.7rem 0 1.25rem 0;
        }

        .hero-subcopy {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.78rem;
            font-weight: 300;
            line-height: 1.8;
            color: #C6C0B5;
            max-width: 34rem;
            margin-bottom: 1.7rem;
        }

        .arch-card-wrap {
            display: flex;
            justify-content: flex-end;
            margin-top: 1.6rem;
        }

        .arch-card {
            background-color: #141413;
            width: 158px;
            padding: 1.35rem 1rem 0.9rem 1rem;
            border-radius: 90px 90px 0 0;
            border: 1px solid rgba(168, 151, 130, 0.25);
            text-align: center;
        }

        .arch-caption {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.56rem;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: #B59F84;
            margin-top: 0.35rem;
        }

        /* Luxury rectangular bronze buttons for Rock, Paper, Scissors */
        .st-key-btn_rock button,
        .st-key-btn_paper button,
        .st-key-btn_scissors button,
        .st-key-btn_random button {
            background-color: var(--bronze) !important;
            color: #FFFFFF !important;
            border: 1px solid var(--bronze) !important;
            border-radius: 0px !important;
            padding: 0.92rem 1.1rem !important;
            font-family: 'Montserrat', sans-serif !important;
            font-size: 0.66rem !important;
            font-weight: 500 !important;
            letter-spacing: 0.24em !important;
            text-transform: uppercase !important;
            transition: all 0.22s ease !important;
            width: 100% !important;
            box-shadow: none !important;
        }

        .st-key-btn_rock button:hover,
        .st-key-btn_paper button:hover,
        .st-key-btn_scissors button:hover,
        .st-key-btn_random button:hover {
            background-color: var(--bronze-hover) !important;
            border-color: #A89782 !important;
            transform: translateY(-1px);
        }

        /* Band 2: Warm Greige Scoreboard & Chronicle */
        .st-key-greige_band {
            background-color: var(--greige) !important;
            color: var(--ink) !important;
            padding: 4rem 6vw 4.2rem 6vw !important;
        }

        .greige-heading {
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(2rem, 3vw, 2.75rem);
            font-weight: 400;
            line-height: 1.12;
            color: var(--ink);
            margin-bottom: 1rem;
        }

        .greige-eyebrow {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.62rem;
            font-weight: 500;
            letter-spacing: 0.21em;
            line-height: 1.75;
            text-transform: uppercase;
            color: var(--muted-dark);
            margin-bottom: 2rem;
        }

        .score-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            border-top: 1px solid rgba(30,29,27,0.22);
            border-bottom: 1px solid rgba(30,29,27,0.22);
            margin-bottom: 2.3rem;
        }

        .score-cell {
            padding: 1.4rem 1.2rem;
            border-right: 1px solid rgba(30,29,27,0.18);
        }

        .score-cell:last-child {
            border-right: none;
        }

        .score-label {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.6rem;
            font-weight: 500;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: var(--muted-dark);
            margin-bottom: 0.45rem;
        }

        .score-num {
            font-family: 'Cormorant Garamond', serif;
            font-size: 2.65rem;
            font-weight: 500;
            line-height: 1;
            color: var(--ink);
        }

        .chronicle-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2.5rem;
            align-items: start;
        }

        .chronicle-prose {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.78rem;
            font-weight: 400;
            line-height: 1.85;
            color: #2E2C28;
        }

        .chronicle-table {
            width: 100%;
            border-collapse: collapse;
            font-family: 'Montserrat', sans-serif;
            font-size: 0.7rem;
            color: var(--ink);
        }

        .chronicle-table th {
            text-align: left;
            font-weight: 500;
            font-size: 0.58rem;
            letter-spacing: 0.2em;
            text-transform: uppercase;
            color: var(--muted-dark);
            padding: 0.55rem 0.4rem;
            border-bottom: 1px solid rgba(30,29,27,0.25);
        }

        .chronicle-table td {
            padding: 0.62rem 0.4rem;
            border-bottom: 1px solid rgba(30,29,27,0.12);
            text-transform: capitalize;
        }

        .tag-pill {
            font-size: 0.56rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            font-weight: 600;
        }

        /* Subtle reset button styled like editorial "learn more" CTA */
        .st-key-btn_reset button {
            background-color: transparent !important;
            color: var(--ink) !important;
            border: none !important;
            border-bottom: 1px solid rgba(30,29,27,0.5) !important;
            border-radius: 0px !important;
            padding: 0.35rem 0.15rem !important;
            font-family: 'Cormorant Garamond', serif !important;
            font-style: italic !important;
            font-size: 1.25rem !important;
            letter-spacing: 0.04em !important;
            width: auto !important;
            box-shadow: none !important;
        }

        .st-key-btn_reset button:hover {
            color: #000000 !important;
            border-bottom-color: #000000 !important;
        }

        /* Band 3: Deep Espresso Philosophy & Rules */
        .st-key-espresso_band {
            background-color: var(--espresso) !important;
            color: var(--cream) !important;
            padding: 4.2rem 6vw 4.5rem 6vw !important;
        }

        .espresso-cards {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.4rem;
        }

        .espresso-card {
            background-color: var(--espresso-card);
            border: 1px solid rgba(243, 240, 234, 0.12);
            padding: 1.75rem 1.4rem;
            min-height: 255px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .espresso-card-title {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.6rem;
            font-weight: 500;
            letter-spacing: 0.22em;
            text-transform: uppercase;
            color: #B59F84;
            margin-bottom: 1rem;
        }

        .rule-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.62rem 0;
            border-bottom: 1px solid rgba(243, 240, 234, 0.09);
            font-family: 'Cormorant Garamond', serif;
            font-size: 1.15rem;
            color: var(--cream);
        }

        .rule-row:last-child {
            border-bottom: none;
        }

        .rule-verb {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.56rem;
            letter-spacing: 0.2em;
            text-transform: uppercase;
            color: #A89782;
        }

        .espresso-headline {
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(1.95rem, 2.8vw, 2.55rem);
            font-weight: 400;
            line-height: 1.12;
            letter-spacing: 0.02em;
            text-transform: uppercase;
            color: #F6F3EC;
            margin: 0.65rem 0 1.15rem 0;
        }

        .espresso-body {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.76rem;
            font-weight: 300;
            line-height: 1.85;
            color: #D2CCC1;
            margin-bottom: 1.7rem;
        }

        .standing-stat {
            font-family: 'Cormorant Garamond', serif;
            font-size: 2.35rem;
            font-weight: 400;
            color: #F5F2EB;
            line-height: 1.05;
        }

        .standing-meta {
            font-family: 'Montserrat', sans-serif;
            font-size: 0.65rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: #A89782;
            margin-top: 0.5rem;
        }

        @media (max-width: 900px) {
            .score-grid, .chronicle-grid, .espresso-cards {
                grid-template-columns: 1fr;
            }
            .score-cell {
                border-right: none;
                border-bottom: 1px solid rgba(30,29,27,0.18);
            }
            .nav-links {
                display: none;
            }
        }
        </style>
        """
    )


def render_header():
    """Render top announcement strip and ivory navigation header."""
    st.html(
        """
        <div class="announcement-bar">
            Now Accepting Challengers for 2026 &nbsp;·&nbsp; Rock, Paper &amp; Scissors &nbsp;·&nbsp; Curated Duel Arena
        </div>
        <nav class="editorial-nav">
            <div class="brand-mark">Atelier RPS</div>
            <div class="nav-right">
                <div class="nav-links">
                    <a href="#arena">Arena</a>
                    <a href="#scoreboard">Scoreboard</a>
                    <a href="#chronicle">Chronicle</a>
                    <a href="#philosophy">Rules</a>
                </div>
                <div class="nav-icons" aria-hidden="true">
                    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="12" cy="12" r="4"/></svg>
                    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M9 12l2 2 4-4"/></svg>
                    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3l2.5 6.5L21 12l-6.5 2.5L12 21l-2.5-6.5L3 12l6.5-2.5z"/></svg>
                </div>
            </div>
        </nav>
        """
    )


def render_hero_band():
    """Render the dark charcoal hero arena with live duel stage and move buttons."""
    with st.container(key="hero_band"):
        st.html('<div id="arena"></div>')
        col_left, col_right = st.columns([1.0, 1.12], gap="large")

        last = st.session_state.last_round
        if last is None:
            player_svg = CHOICE_SVGS["idle"]
            comp_svg = CHOICE_SVGS["idle"]
            player_label = "Awaiting"
            comp_label = "Awaiting"
            outcome_cls = "outcome-draw"
            outcome_text = "Select rock, paper or scissors to begin"
        else:
            player_svg = CHOICE_SVGS[last["player"]]
            comp_svg = CHOICE_SVGS[last["computer"]]
            player_label = last["player"]
            comp_label = last["computer"]
            if last["result"] == "win":
                outcome_cls = "outcome-win"
                outcome_text = f"Round {last['round']:02d} · You Win!"
            elif last["result"] == "lose":
                outcome_cls = "outcome-lose"
                outcome_text = f"Round {last['round']:02d} · You Lose!"
            else:
                outcome_cls = "outcome-draw"
                outcome_text = f"Round {last['round']:02d} · It's a Draw!"

        with col_left:
            st.html(
                f"""
                <div class="duel-frame">
                    <div class="duel-eyebrow">Curated Matchup Stage</div>
                    <div class="duel-stage">
                        <div class="duel-side">
                            <div class="duel-side-label">Your Move</div>
                            <div class="duel-icon">{player_svg}</div>
                            <div class="duel-choice-name">{player_label}</div>
                        </div>
                        <div class="duel-vs">vs</div>
                        <div class="duel-side">
                            <div class="duel-side-label">Computer</div>
                            <div class="duel-icon">{comp_svg}</div>
                            <div class="duel-choice-name">{comp_label}</div>
                        </div>
                    </div>
                    <div class="outcome-badge {outcome_cls}">{outcome_text}</div>
                </div>
                <div class="script-tagline">where strategy meets fortune to create a bit of magic</div>
                """
            )

        with col_right:
            st.html(
                """
                <div class="hero-copy-wrap">
                    <div class="duel-eyebrow">Offering Classic Dueling</div>
                    <h1 class="hero-headline">
                        Surround yourself with timeless strategy in every round of play.
                    </h1>
                    <p class="hero-subcopy">
                        Step up to the editorial arena. Each selection pits your intuition directly against the house's randomized choice using the classic Rock, Paper, Scissors ruleset.
                    </p>
                </div>
                """
            )

            b1, b2, b3 = st.columns(3, gap="small")
            with b1:
                st.button(
                    "ROCK",
                    key="btn_rock",
                    use_container_width=True,
                    on_click=play_round,
                    args=("rock",),
                )
            with b2:
                st.button(
                    "PAPER",
                    key="btn_paper",
                    use_container_width=True,
                    on_click=play_round,
                    args=("paper",),
                )
            with b3:
                st.button(
                    "SCISSORS",
                    key="btn_scissors",
                    use_container_width=True,
                    on_click=play_round,
                    args=("scissors",),
                )

            total_rounds = (
                st.session_state.wins
                + st.session_state.losses
                + st.session_state.draws
            )
            st.html(
                f"""
                <div class="arch-card-wrap">
                    <div class="arch-card">
                        {BOTANICAL_ARCH_SVG}
                        <div class="arch-caption">Round {total_rounds:02d}</div>
                    </div>
                </div>
                """
            )


def render_greige_band():
    """Render the warm greige scoreboard and round-by-round chronicle."""
    wins = st.session_state.wins
    losses = st.session_state.losses
    draws = st.session_state.draws
    total = wins + losses + draws
    win_rate = f"{(wins / total * 100):.0f}%" if total > 0 else "—"

    with st.container(key="greige_band"):
        st.html(
            f"""
            <div id="scoreboard"></div>
            <h2 class="greige-heading">
                From opening move to final tally, no detail is too small for our arena. We track every round with care.
            </h2>
            <div class="greige-eyebrow">
                Working round-by-round against the computer, we maintain a precise chronicle of your session fortune.
            </div>
            <div class="score-grid">
                <div class="score-cell">
                    <div class="score-label">Wins</div>
                    <div class="score-num">{wins:02d}</div>
                </div>
                <div class="score-cell">
                    <div class="score-label">Losses</div>
                    <div class="score-num">{losses:02d}</div>
                </div>
                <div class="score-cell">
                    <div class="score-label">Draws</div>
                    <div class="score-num">{draws:02d}</div>
                </div>
                <div class="score-cell">
                    <div class="score-label">Win Rate</div>
                    <div class="score-num">{win_rate}</div>
                </div>
            </div>
            """
        )

        st.html('<div id="chronicle"></div>')
        recent = st.session_state.history[:6]
        if recent:
            rows_html = "".join(
                f"""
                <tr>
                    <td>#{item['round']:02d}</td>
                    <td>{item['player']}</td>
                    <td>{item['computer']}</td>
                    <td><span class="tag-pill">{item['result']}</span></td>
                </tr>
                """
                for item in recent
            )
            table_block = f"""
                <table class="chronicle-table">
                    <thead>
                        <tr>
                            <th>Round</th>
                            <th>Player</th>
                            <th>Computer</th>
                            <th>Outcome</th>
                        </tr>
                    </thead>
                    <tbody>{rows_html}</tbody>
                </table>
            """
        else:
            table_block = """
                <p class="chronicle-prose">
                    No rounds have been recorded in this session yet. Choose <strong>Rock</strong>, <strong>Paper</strong>, or <strong>Scissors</strong> in the dark arena above to record your inaugural duel.
                </p>
            """

        st.html(
            f"""
            <div class="chronicle-grid">
                <div class="chronicle-prose">
                    Every duel in <strong>Atelier RPS</strong> preserves the pure mechanics of your original script: clean input handling, impartial random selection from the computer, and transparent scoring across wins, losses, and draws.
                    <br><br>
                    Current Win Streak: <strong>{st.session_state.streak}</strong> &nbsp;·&nbsp; Best Session Streak: <strong>{st.session_state.best_streak}</strong> &nbsp;·&nbsp; Total Duels Played: <strong>{total}</strong>.
                </div>
                <div>{table_block}</div>
            </div>
            """
        )

        _, right_action = st.columns([4, 1])
        with right_action:
            st.button("reset tally", key="btn_reset", on_click=reset_session)


def render_espresso_band():
    """Render the deep espresso bottom section with rules triad and quick-play action."""
    wins = st.session_state.wins
    losses = st.session_state.losses
    draws = st.session_state.draws
    total = wins + losses + draws

    if total == 0:
        verdict_title = "Fresh Canvas"
        verdict_sub = "Play your first duel to establish a standing"
    elif wins > losses:
        verdict_title = "Player Leads"
        verdict_sub = f"Ahead by {wins - losses} over the house"
    elif losses > wins:
        verdict_title = "House Leads"
        verdict_sub = f"Trailing by {losses - wins} · rally back"
    else:
        verdict_title = "Evenly Matched"
        verdict_sub = f"Deadlocked at {wins} wins apiece"

    with st.container(key="espresso_band"):
        st.html('<div id="philosophy"></div>')
        col_cards, col_copy = st.columns([1.1, 1.0], gap="large")

        with col_cards:
            st.html(
                f"""
                <div class="espresso-cards">
                    <div class="espresso-card">
                        <div class="espresso-card-title">The Rules Triad</div>
                        <div>
                            <div class="rule-row"><span>Rock</span><span class="rule-verb">Crushes</span><span>Scissors</span></div>
                            <div class="rule-row"><span>Paper</span><span class="rule-verb">Covers</span><span>Rock</span></div>
                            <div class="rule-row"><span>Scissors</span><span class="rule-verb">Cuts</span><span>Paper</span></div>
                        </div>
                        <div class="standing-meta">Matching moves yield a draw</div>
                    </div>
                    <div class="espresso-card">
                        <div class="espresso-card-title">Session Standing</div>
                        <div>
                            <div class="standing-stat">{verdict_title}</div>
                            <div class="standing-meta">{verdict_sub}</div>
                        </div>
                        <div class="standing-meta">W {wins} · L {losses} · D {draws}</div>
                    </div>
                </div>
                <div class="script-tagline">expertly cultivating every round of classic chance &amp; intuition</div>
                """
            )

        with col_copy:
            st.html(
                """
                <div class="duel-eyebrow">Behind The Classic Game</div>
                <h2 class="espresso-headline">
                    Proudly curating timeless duels with effortless clarity
                </h2>
                <p class="espresso-body">
                    Built directly atop your <code>get_winner(player, computer)</code> logic from <code>main.py</code>, this Streamlit edition replaces the terminal prompt loop with a calm, editorial interface—keeping every outcome instantaneous and verifiable.
                </p>
                """
            )
            st.button(
                "PLAY RANDOM MOVE",
                key="btn_random",
                on_click=play_random_round,
            )


def main():
    st.set_page_config(
        page_title="Atelier RPS · Rock Paper Scissors",
        page_icon="✦",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    init_state()
    inject_luxury_css()
    render_header()
    render_hero_band()
    render_greige_band()
    render_espresso_band()


if __name__ == "__main__":
    main()
