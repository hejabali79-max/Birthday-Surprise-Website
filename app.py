import streamlit as st
import random
import time
from pathlib import Path

# ==========================================================
# BIRTHDAY SURPRISE FOR ASAD - STREAMLIT EDITION
# Converted from the supplied 8-phase PyQt5 application.
# Put your JPG / JPEG / PNG / WEBP photos in the memories folder.
# ==========================================================

FIANCEE_NAME = "Asad Khan"
NICKNAME = "Hubby"
APP_TITLE = "A Birthday Surprise For Asad ❤️"
BASE_FOLDER = Path(__file__).resolve().parent
MEMORY_FOLDER = BASE_FOLDER / "memories"

LOVE_NOTES = [
    "Your smile can turn an ordinary day into my favorite day. ❤️",
    "I love the way you make my heart feel at home.",
    "You are my favorite person to laugh with.",
    "Even the smallest moments feel special when they include you.",
    "I am grateful that our paths crossed.",
    "Your happiness will always matter to me.",
    "I love hearing about your dreams and plans.",
    "You make my world a little brighter just by being in it.",
    "I want to keep making beautiful memories with you.",
    "You are the sweetest part of so many of my thoughts.",
    "I love your playful side and the way you make me smile.",
    "You deserve kindness, peace, and every beautiful thing.",
    "I will always cheer for your goals.",
    "You make distance feel smaller and love feel stronger.",
    "I love the little things that make you uniquely you.",
    "Your voice is one of my favorite sounds.",
    "I want to celebrate your wins, big and small.",
    "You remind me that love can be gentle and joyful.",
    "I hope I never stop finding new reasons to admire you.",
    "You are worth every effort it takes to make you smile.",
    "I love sharing silly jokes and quiet moments with you.",
    "You make my heart do its happiest little dance.",
    "I want to be someone you can always count on.",
    "Your dreams deserve a thousand chances.",
    "I love how one message from you can change my mood.",
    "You are a beautiful chapter in my life.",
    "I want to learn, grow, and become better alongside you.",
    "You make even simple conversations memorable.",
    "I admire the person you are and the person you are becoming.",
    "I choose to appreciate you, not just today but every day.",
    "I hope life gives you countless reasons to laugh.",
    "You are my favorite notification. 💗",
    "I love the thought of all the memories still waiting for us.",
    "Your kindness is one of the things I treasure most.",
    "I want to hold your hand through every season of life.",
    "You make my heart feel understood.",
    "I love that I can be playful and sincere with you.",
    "I will never take the joy you bring for granted.",
    "You deserve a love that feels safe, honest, and patient.",
    "I am proud of you, even for the battles nobody sees.",
    "You make the future feel full of possibility.",
    "I want to keep discovering the world with you.",
    "You are loved more than this little note can explain.",
    "I would still pick your smile in a room full of sunshine.",
    "Thank you for being part of my story.",
    "I love your hopes, your ideas, and your beautiful heart.",
    "No matter how busy life gets, you are important to me.",
    "I want our love to keep growing through care and respect.",
    "You are my favorite reason to believe in beautiful tomorrows.",
    "And my biggest reason: you are simply you. I love you, Hubby. ❤️"
]

LETTER_TEXT = (
    f"My Dearest {FIANCEE_NAME}, My Sweet {NICKNAME}, ❤️\n\n"
    "I don't know where to begin, because sometimes my heart "
    "has so many feelings that words cannot explain them.\n\n"
    "You are not just someone special in my life. You are the "
    "person who makes ordinary moments feel beautiful. Your "
    "happiness matters to me, your smile means more than you know, "
    "and the thought of you can make my hardest days brighter.\n\n"
    "I want us to laugh over silly things, share secrets, celebrate "
    "tiny victories, support each other on difficult days and "
    "create memories that we will smile about years later.\n\n"
    "I cannot promise that every day will be perfect. But I can "
    "promise that I will always value our bond and do my best "
    "to fill our journey with kindness, respect, patience and love.\n\n"
    "Happy Birthday once again, my precious Hubby! May life give "
    "you every happiness your heart deserves. May your dreams "
    "find their way to reality, and may you always have reasons "
    "to smile.\n\n"
    "With all my love,\nForever Yours, ❤️\nYour Love 💕"
)

FINAL_MESSAGE = (
    f"Dear {NICKNAME},\n\n"
    f"{FIANCEE_NAME}, you make ordinary moments feel special. "
    "I hope this little birthday surprise reminds you how deeply "
    "you are cherished. May your days be filled with peace, "
    "laughter, beautiful dreams, and every happiness your heart "
    "can hold.\n\n"
    "No matter how many birthdays come and go, I will always "
    "wish for your smile to stay bright. Happy Birthday, my love.\n\n"
    "Forever sending you love,\nYour Hejab 💗"
)

# -------------------- STREAMLIT CONFIG --------------------
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- SESSION STATE --------------------
defaults = {
    "page": 0,
    "wish_done": False,
    "letter_open": False,
    "gallery_index": 0,
    "gallery_playing": True,
    "love_order": [],
    "love_opened": [],
    "love_current": None,
    "celebration_started": None,
    "final_open": False,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

if not st.session_state.love_order:
    order = list(range(len(LOVE_NOTES)))
    random.shuffle(order)
    st.session_state.love_order = order

# -------------------- CUSTOM DESIGN --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Playfair+Display:wght@400;500;600;700&family=Poppins:wght@300;400;500;600&display=swap');

.stApp {
    background:
      radial-gradient(circle at 12% 15%, rgba(255,190,215,.42), transparent 28%),
      radial-gradient(circle at 88% 80%, rgba(217,185,111,.20), transparent 25%),
      linear-gradient(135deg, #fff6fa 0%, #fce7f0 48%, #fff9f3 100%);
    color: #58384a;
}
[data-testid="stHeader"] { background: rgba(255,246,250,.75); }
.block-container { max-width: 1100px; padding-top: 2rem; padding-bottom: 3rem; }
h1,h2,h3,p,div,span,label { font-family: 'Poppins', sans-serif; }
h1,h2,h3 { color: #9c456d; }
.hero-title {
    font-family: 'DM Serif Display', serif;
    text-align:center; color:#a94472;
    font-size: clamp(2.4rem, 6vw, 4.6rem);
    line-height:1.12; margin:.4rem 0;
    text-shadow: 0 4px 18px rgba(169,68,114,.13);
}
.hero-subtitle { text-align:center; color:#8c687a; font-size:1.08rem; }
.eyebrow { text-align:center; color:#b28b43; letter-spacing:.28em; font-size:.78rem; font-weight:600; }
.love-card {
    background:rgba(255,255,255,.78); border:1px solid #e7c98d;
    border-radius:24px; padding:clamp(18px,4vw,34px);
    box-shadow:0 15px 45px rgba(126,65,91,.10);
    margin:14px 0;
}
.letter-card {
    background:linear-gradient(145deg,#fffdfd,#fff0f6);
    color:#75445a; border:2px solid #d9b96f; border-radius:22px;
    padding:clamp(20px,4vw,38px); white-space:pre-wrap;
    line-height:1.95; font-family:'Playfair Display',serif;
    font-size:1.05rem; box-shadow:0 16px 40px rgba(126,65,91,.12);
}
.gold-text { color:#b28b43; }
.pink-text { color:#d66e9c; }
.teal-text { color:#588e88; }
.center { text-align:center; }
.big-heart { font-size:3.3rem; text-align:center; animation: heartbeat 1.5s infinite; }
@keyframes heartbeat { 0%,100%{transform:scale(1)} 15%{transform:scale(1.12)} 30%{transform:scale(1)} 45%{transform:scale(1.08)} }
.float { display:inline-block; animation: float 3s ease-in-out infinite; }
@keyframes float { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-12px)} }
.sparkles { text-align:center; font-size:1.5rem; letter-spacing:.55rem; animation: glow 2s ease-in-out infinite alternate; }
@keyframes glow { from{opacity:.55;filter:drop-shadow(0 0 2px #e7b9ce)} to{opacity:1;filter:drop-shadow(0 0 9px #d9b96f)} }
.cake { font-size:clamp(6rem,18vw,11rem); text-align:center; line-height:1.35; filter:drop-shadow(0 12px 12px rgba(150,70,105,.18)); }
.candle-row { text-align:center; font-size:2.2rem; letter-spacing:1rem; animation: flicker .8s infinite alternate; }
@keyframes flicker { from{filter:brightness(1)} to{filter:brightness(1.35) drop-shadow(0 0 8px #ffb347)} }
.jar { font-size:7rem; text-align:center; animation: float 3s ease-in-out infinite; }
.rose { font-size:6rem; text-align:center; animation: bloom 4s ease-in-out infinite alternate; }
@keyframes bloom { from{transform:scale(.85) rotate(-4deg)} to{transform:scale(1.08) rotate(4deg)} }
.stars { text-align:center; font-size:2rem; letter-spacing:.5rem; animation: twinkle 2s infinite alternate; }
@keyframes twinkle { from{opacity:.45} to{opacity:1;text-shadow:0 0 16px #d9b96f} }
div.stButton > button {
    border:1.5px solid #d9b96f !important;
    border-radius:999px !important;
    background:linear-gradient(135deg,#d9b96f,#f0d99f) !important;
    color:#35263a !important; font-weight:600 !important;
    padding:.65rem 1.35rem !important;
    min-height:2.8rem;
    transition:all .2s ease;
}
div.stButton > button:hover {
    transform:translateY(-2px);
    box-shadow:0 8px 20px rgba(169,68,114,.18);
    border-color:#c97b9e !important;
}
div.stButton > button:disabled { opacity:.45; }
div[data-testid="stImage"] img { border:3px solid #d9b96f; border-radius:20px; }
div[data-testid="stProgress"] > div > div { background:#d66e9c; }
hr { border-color:rgba(217,185,111,.45); }
footer {visibility:hidden;}
#MainMenu {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------- HELPERS --------------------
def go(page):
    st.session_state.page = page
    st.rerun()

def reset_surprise():
    st.session_state.page = 0
    st.session_state.wish_done = False
    st.session_state.letter_open = False
    st.session_state.gallery_index = 0
    st.session_state.gallery_playing = True
    order = list(range(len(LOVE_NOTES)))
    random.shuffle(order)
    st.session_state.love_order = order
    st.session_state.love_opened = []
    st.session_state.love_current = None
    st.session_state.celebration_started = None
    st.session_state.final_open = False
    st.rerun()

def header(eyebrow, title, subtitle=""):
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="hero-subtitle">{subtitle}</div>', unsafe_allow_html=True)
    st.markdown('<div class="sparkles">✧　♡　✧　♡　✧</div>', unsafe_allow_html=True)

def nav_footer():
    st.markdown("---")
    left, right = st.columns([1, 1])
    with left:
        if st.button("↶ Start Again", key="footer_restart", use_container_width=True):
            reset_surprise()
    with right:
        st.caption("Made with love, just for you. ❤️")

# -------------------- PHASE 1: WELCOME --------------------
def page_welcome():
    st.markdown("<br><br>", unsafe_allow_html=True)
    header("A LITTLE SURPRISE FOR YOU", "A Little Surprise For You", "♡　♡　♡")
    st.markdown('<div class="big-heart">💗</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-title">{FIANCEE_NAME}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-subtitle"><i>To My Dearest {NICKNAME} 💗</i></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    _, center, _ = st.columns([1, 1.3, 1])
    with center:
        if st.button("Open Your Surprise 💝", use_container_width=True):
            go(1)

# -------------------- PHASE 2: CELEBRATION --------------------
def page_celebration():
    header("✧ A SPECIAL DAY ✧", "HAPPY BIRTHDAY", FIANCEE_NAME.upper())
    st.markdown(f'<div class="hero-title gold-text">{FIANCEE_NAME.upper()}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-subtitle"><i>My Sweet {NICKNAME} ♡</i></div>', unsafe_allow_html=True)
    st.markdown('<div class="center" style="font-size:4rem">🎂　🎀　🎂</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="love-card center">
      May your life always be filled with happiness,<br>
      beautiful dreams, endless smiles and love. 💕<br><br>
      <b class="gold-text">You are my favorite blessing. ❤️</b>
    </div>
    """, unsafe_allow_html=True)
    _, c, _ = st.columns([1, 1.5, 1])
    with c:
        if st.button("Continue To Your Birthday Cake ➜", use_container_width=True):
            go(2)

# -------------------- PHASE 3: CAKE & WISH --------------------
def page_cake():
    header("A CAKE MADE WITH LOVE", "Make a Birthday Wish", "Three candles, a thousand wishes... 💗")
    st.markdown('<div class="candle-row">🕯️　🕯️　🕯️</div>', unsafe_allow_html=True)
    st.markdown('<div class="cake">🎂</div>', unsafe_allow_html=True)
    if not st.session_state.wish_done:
        st.info("Close your eyes, make a wish and click below!")
        _, c, _ = st.columns([1, 1.5, 1])
        with c:
            if st.button("Make a Wish, Hubby! 💗", use_container_width=True):
                st.session_state.wish_done = True
                st.session_state.celebration_started = time.time()
                st.balloons()
                st.rerun()
    else:
        st.markdown("""
        <div class="love-card center">
          <h2>All your candles are out! ✨</h2>
          May every wish in your heart come true.<br>
          May your smile never fade.<br>
          I love you, my Hubby! ❤️
        </div>
        """, unsafe_allow_html=True)
        st.success("Your birthday wish is complete! 💕")
        _, c, _ = st.columns([1, 1.5, 1])
        with c:
            if st.button("Continue To Your Love Letter 💌", use_container_width=True):
                go(3)

# -------------------- PHASE 4: LOVE LETTER --------------------
def page_letter():
    header("A LETTER FROM MY HEART", "A Letter From My Heart",
           "Some feelings are too beautiful to stay unspoken...")
    if not st.session_state.letter_open:
        _, c, _ = st.columns([1, 1.5, 1])
        with c:
            if st.button("Open My Letter 💌", use_container_width=True):
                st.session_state.letter_open = True
                st.rerun()
        st.markdown('<div class="letter-card center">A letter is waiting to be opened, written with endless love. 💗</div>', unsafe_allow_html=True)
    else:
        # CSS reveal gives a browser-friendly typewriter-style presentation.
        st.markdown(
            '<div class="letter-card" style="animation:fadeIn 1.4s ease-in-out;">'
            + LETTER_TEXT.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            + '</div><style>@keyframes fadeIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}</style>',
            unsafe_allow_html=True
        )
        st.success("Letter delivered with endless love! 💌")
        if st.button("Continue To Our Memories 📸", use_container_width=True):
            go(4)

# -------------------- PHASE 5: MEMORIES GALLERY --------------------
def get_photos():
    if not MEMORY_FOLDER.exists():
        return []
    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    return sorted([p for p in MEMORY_FOLDER.iterdir() if p.is_file() and p.suffix.lower() in extensions],
                  key=lambda p: p.name.lower())

def page_memories():
    header("OUR STORY IN PICTURES", "Our Beautiful Memories",
           "Every picture holds a little piece of my heart. ❤️")
    photos = get_photos()
    if photos:
        st.session_state.gallery_index %= len(photos)
        photo = photos[st.session_state.gallery_index]
        _, c, _ = st.columns([.5, 2, .5])
        with c:
            st.image(str(photo), use_container_width=True)
        captions = [
            "A moment I wish I could relive. ❤️",
            "One picture, a thousand feelings. 💗",
            "My favorite memories have you in them. 🥹",
            "Every little moment is special with you. 🌸",
            "A beautiful memory, forever in my heart. 💕"
        ]
        st.markdown(f'<p class="center gold-text"><i>{captions[st.session_state.gallery_index % len(captions)]}</i></p>', unsafe_allow_html=True)
        st.markdown(f'<p class="center teal-text">Memory {st.session_state.gallery_index + 1} of {len(photos)}</p>', unsafe_allow_html=True)
        a, b, c = st.columns(3)
        with a:
            if st.button("❮ Previous", use_container_width=True):
                st.session_state.gallery_index = (st.session_state.gallery_index - 1) % len(photos)
                st.rerun()
        with b:
            label = "⏸ Pause" if st.session_state.gallery_playing else "▶ Play"
            if st.button(label, use_container_width=True):
                st.session_state.gallery_playing = not st.session_state.gallery_playing
                st.rerun()
        with c:
            if st.button("Next ❯", use_container_width=True):
                st.session_state.gallery_index = (st.session_state.gallery_index + 1) % len(photos)
                st.rerun()
        if st.session_state.gallery_playing:
            st.caption("Slideshow is marked as playing. Use Next to advance photos; browser hosting does not run the original PyQt timer.")
    else:
        st.markdown("""
        <div class="love-card center">
          <h2>No Memories Found! 💗</h2>
          Add JPG, JPEG, PNG or WEBP pictures inside the <b>memories</b> folder.<br>
          Your memories are waiting for you...
        </div>
        """, unsafe_allow_html=True)
        st.caption("0 Photos Found")
    if st.button("Continue To 50 Reasons I Love You 💕", use_container_width=True):
        go(5)

# -------------------- PHASE 6: 50 LOVE NOTES --------------------
def page_love_jar():
    header("50 LITTLE REMINDERS", "A Jar Full of Love",
           f"50 little reminders of how special you are, {NICKNAME}. 💗")
    st.markdown('<div class="jar">🫙</div>', unsafe_allow_html=True)
    opened = len(st.session_state.love_opened)
    st.progress(opened / len(LOVE_NOTES), text=f"{opened} of 50 love notes opened")
    if st.session_state.love_current is None:
        note_label = "A little note, just for you..."
        note = "Every folded note holds a little piece of my heart. ❤️"
    else:
        note_label = f"LOVE NOTE {opened:02d} / 50 ✨"
        note = LOVE_NOTES[st.session_state.love_current]
    st.markdown(f'<div class="love-card center"><b class="pink-text">{note_label}</b><br><br><i>{note}</i></div>', unsafe_allow_html=True)
    if opened < len(LOVE_NOTES):
        _, c, _ = st.columns([1, 1.5, 1])
        with c:
            if st.button("Pick a Love Note 💌", use_container_width=True):
                next_index = st.session_state.love_order[opened]
                st.session_state.love_current = next_index
                st.session_state.love_opened.append(next_index)
                st.rerun()
    else:
        st.success("You opened every little note! ❤️")
        st.markdown('<p class="center gold-text">I would fill a thousand more with reasons to make you smile.</p>', unsafe_allow_html=True)
    if st.button("Open Your Final Surprise 💖", use_container_width=True):
        go(6)

# -------------------- PHASE 7: FINAL SURPRISE --------------------
def page_final():
    header("ONE LAST THING, MY LOVE", f"For You, My {NICKNAME} 💗",
           "A little ending to this surprise, and a reminder that my love has no ending.")
    st.markdown('<div class="big-heart">💗</div>', unsafe_allow_html=True)
    st.markdown('<div class="stars">✦　✧　★　✧　✦</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="letter-card center">{FINAL_MESSAGE.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
    st.balloons()
    a, b = st.columns(2)
    with a:
        if st.button("Enter Our Universe ✨", use_container_width=True):
            go(7)
    with b:
        if st.button("Replay Our Birthday Surprise ↺", use_container_width=True):
            reset_surprise()

# -------------------- PHASE 8: THE UNIVERSE OF US --------------------
def page_universe():
    header("✦ OUR OWN LITTLE UNIVERSE ✦", "The Universe of Us",
           "Two stars, one beautiful story, and a thousand memories.")
    st.markdown('<div class="stars">✦　⋆　✧　★　✧　⋆　✦</div>', unsafe_allow_html=True)
    st.markdown('<div class="rose">🌹</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="love-card center">
      <h2>Two stars, one beautiful story ✨</h2>
      In every universe, in every lifetime,<br>
      may kindness, laughter and love always find us.<br><br>
      You are one of my most beautiful blessings,<br>
      and I hope your future shines as brightly as the stars.<br><br>
      <b class="gold-text">Happy Birthday, Asad Khan. ❤️</b>
    </div>
    """, unsafe_allow_html=True)
    if st.session_state.celebration_started is None:
        st.session_state.celebration_started = time.time()
    elapsed = max(0, int(time.time() - st.session_state.celebration_started))
    hours, rem = divmod(elapsed, 3600)
    minutes, seconds = divmod(rem, 60)
    st.markdown(f'<p class="center teal-text">Our little celebration: {hours:02d}:{minutes:02d}:{seconds:02d}</p>', unsafe_allow_html=True)
    st.markdown('<p class="center">May our story always be filled with stars, roses and beautiful memories. 💛</p>', unsafe_allow_html=True)
    if st.button("Replay Our Beautiful Story ↺", use_container_width=True):
        reset_surprise()

# -------------------- TOP PROGRESS / NAVIGATION --------------------
pages = [
    "Welcome", "Celebration", "Birthday Cake", "Love Letter",
    "Memories", "50 Love Notes", "Final Surprise", "Universe of Us"
]
current = st.session_state.page
st.markdown(f'<p class="center teal-text">A BIRTHDAY JOURNEY FOR {FIANCEE_NAME.upper()} · PHASE {current + 1} OF 8</p>', unsafe_allow_html=True)
st.progress((current + 1) / 8)
with st.expander("♡ Birthday journey", expanded=False):
    for i, name in enumerate(pages):
        st.write(("💗 " if i == current else "　") + f"{i + 1}. {name}")

# -------------------- PAGE ROUTER --------------------
page_functions = [
    page_welcome, page_celebration, page_cake, page_letter,
    page_memories, page_love_jar, page_final, page_universe
]
page_functions[current]()
