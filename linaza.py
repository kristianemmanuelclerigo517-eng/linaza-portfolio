
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Steve V. Linaza | Portfolio",
    page_icon="⚡",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"


def show_image(filename, caption=None):
    path = IMAGE_DIR / filename

    if path.exists():
        st.image(str(path), caption=caption, use_container_width=True)
    else:
        st.markdown(f"""
        <div class="image-placeholder">
            <span>✦</span>
            <p>{filename}</p>
            <small>Add this image to your images folder</small>
        </div>
        """, unsafe_allow_html=True)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800;900&family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #09121e;
    --panel: #111f30;
    --cyan: #00e5ff;
    --orange: #ff713b;
    --white: #f2f6fa;
}

.stApp {
    background: var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.8rem;
    padding-bottom: 4rem;
}

header, footer {
    visibility: hidden;
}

h1, h2, h3, h4 {
    color: var(--white) !important;
    font-family: 'Barlow Condensed', sans-serif !important;
    text-transform: uppercase;
}

p, li {
    color: #d0dbe6;
}

.top-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #314357;
    padding-bottom: 18px;
    margin-bottom: 28px;
    gap: 15px;
}

.logo {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 30px;
    font-weight: 900;
    color: white;
}

.logo span {
    color: var(--cyan);
}

.header-tag {
    color: var(--cyan);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 3px;
    text-align: right;
}

div[role="radiogroup"] {
    gap: 8px;
    flex-wrap: wrap;
}

div[role="radiogroup"] label {
    background: #111f30 !important;
    border: 1px solid #34465a;
    border-radius: 5px;
    padding: 8px 15px;
    font-size: 12px;
    font-weight: 700;
}

div[role="radiogroup"] label:hover {
    border-color: var(--cyan);
    color: var(--cyan);
}

.hero-tag, .section-tag {
    color: var(--cyan);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
}

.hero-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: clamp(65px, 10vw, 120px);
    font-weight: 900;
    line-height: .82;
    color: white;
    margin-top: 20px;
}

.hero-title span {
    color: var(--cyan);
}

.hero-subtitle {
    color: #a8bacb;
    font-size: 15px;
    line-height: 1.8;
    max-width: 490px;
    margin-top: 25px;
}

.section-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: clamp(42px, 6vw, 70px);
    font-weight: 900;
    line-height: .95;
    margin-bottom: 20px;
}

.hero-panel {
    background: linear-gradient(135deg, #132c42, #0d1929);
    border: 1px solid #25445a;
    padding: 24px;
    margin-top: 15px;
}

.hero-panel-label {
    color: var(--cyan);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-panel-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 34px;
    font-weight: 800;
    color: white;
    margin-top: 10px;
}

.feature-card {
    background: var(--panel);
    border: 1px solid #263d52;
    border-top: 3px solid var(--cyan);
    padding: 24px;
    min-height: 190px;
    margin-bottom: 15px;
}

.feature-card.orange {
    border-top-color: var(--orange);
}

.feature-card-number {
    color: var(--cyan);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.feature-card-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 30px;
    font-weight: 800;
    color: white;
    margin-top: 20px;
}

.feature-card-text {
    font-size: 13px;
    line-height: 1.7;
    color: #a8bacb;
    margin-top: 8px;
}

.stat-box {
    background: #111f30;
    padding: 20px;
    border-left: 3px solid var(--orange);
    margin-bottom: 12px;
}

.stat-label {
    color: #8fa5b9;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.stat-value {
    color: white;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 26px;
    font-weight: 800;
    margin-top: 8px;
}

.education-card {
    background: #111f30;
    border: 1px solid #263d52;
    padding: 26px;
    margin-top: 12px;
    margin-bottom: 18px;
}

.education-card.highschool {
    border-left: 4px solid var(--orange);
}

.education-card.college {
    border-left: 4px solid var(--cyan);
}

.education-level {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 3px;
    color: var(--cyan);
}

.education-school {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 32px;
    font-weight: 800;
    color: white;
    margin-top: 10px;
    margin-bottom: 12px;
}

.education-description {
    color: #a8bacb;
    font-size: 14px;
    line-height: 1.9;
}

.image-placeholder {
    min-height: 220px;
    background: #13283a;
    border: 1px dashed #416078;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: var(--cyan);
}

.image-placeholder span {
    font-size: 40px;
}

.image-placeholder p {
    color: white;
    font-weight: 700;
    margin-top: 10px;
}

.image-placeholder small {
    color: #9aabba;
}

.footer {
    border-top: 1px solid #314357;
    margin-top: 65px;
    padding-top: 20px;
    display: flex;
    justify-content: space-between;
    color: #8295a8;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    gap: 10px;
}

.stButton button {
    background: var(--cyan);
    color: #09121e;
    border: none;
    border-radius: 3px;
    font-weight: 900;
}

@media(max-width: 700px) {
    .hero-title {
        font-size: 65px;
    }
    .logo {
        font-size: 23px;
    }
}
</style>
""", unsafe_allow_html=True)


# ================= HEADER =================
st.markdown("""
<div class="top-header">
    <div class="logo">STEVE V. LINAZA<span> //</span></div>
    <div class="header-tag">
        PERSONAL PORTFOLIO<br>
        STUDENT PROFILE / 2026
    </div>
</div>
""", unsafe_allow_html=True)


# ================= NAVIGATION =================
page = st.radio(
    "Main Navigation",
    ["HOME", "ABOUT", "DRAMAS", "GAMING", "VOLLEYBALL", "ENGINEERING"],
    horizontal=True,
    label_visibility="collapsed"
)

st.write("")


# ================= HOME =================
if page == "HOME":

    left, right = st.columns([1.2, 0.8], gap="large")

    with left:
        st.markdown("""
        <div class="hero-tag">✦ WELCOME TO MY DIGITAL SPACE</div>
        <div class="hero-title">
            BUILT TO<br>
            <span>EXPLORE.</span><br>
            MADE TO<br>
            GROW.
        </div>
        <div class="hero-subtitle">
            Hi! I'm Steve V. Linaza. Welcome to my personal portfolio,
            where I share my interests, hobbies, educational journey,
            and curiosity about the world of engineering.
        </div>
        """, unsafe_allow_html=True)

        st.write("**STEVE V. LINAZA**")
        st.caption("Student | Gamer | Volleyball Enthusiast")

        st.markdown("""
        <div class="hero-panel">
            <div class="hero-panel-label">MY PERSONAL MOTTO</div>
            <div class="hero-panel-title">
                KEEP LEARNING.<br>KEEP MOVING FORWARD.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        show_image("profile.jpg", "Steve V. Linaza")

        st.markdown("""
        <div style="background:#00e5ff;padding:22px;margin-top:12px;">
            <div style="color:#09121e;font-size:10px;font-weight:900;
                        letter-spacing:3px;">PERSONALITY CHECK</div>
            <div style="font-family:'Barlow Condensed';color:#09121e;
                        font-size:32px;font-weight:900;margin-top:8px;">
                CURIOUS.<br>ACTIVE.<br>CREATIVE.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-tag">/// QUICK OVERVIEW</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">MY INTEREST ZONE</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    cards = [
        ("01 / ENTERTAINMENT", "DRAMA SERIES",
         "Enjoying stories, characters, and different kinds of entertainment."),
        ("02 / DIGITAL WORLD", "MOBILE GAMING",
         "Playing games that challenge strategy, quick thinking, and teamwork."),
        ("03 / SPORTS", "VOLLEYBALL",
         "Staying active, improving skills, and enjoying teamwork.")
    ]

    for col, (number, title, description) in zip([c1, c2, c3], cards):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-card-number">{number}</div>
                <div class="feature-card-title">{title}</div>
                <div class="feature-card-text">{description}</div>
            </div>
            """, unsafe_allow_html=True)


# ================= ABOUT =================
elif page == "ABOUT":

    st.markdown('<div class="section-tag">/// 01 — PERSONAL PROFILE</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">THE PERSON<br>BEHIND THE PROFILE.</div>',
                unsafe_allow_html=True)

    left, right = st.columns([0.85, 1.15], gap="large")

    with left:
        show_image("profile.jpg")

    with right:
        st.markdown("""
        ### Hello, I'm Steve!

        I am **Steve V. Linaza**, a student with different interests
        and hobbies that make my everyday life enjoyable.

        I like watching dramas because I enjoy following interesting
        stories and discovering different characters. I also spend
        some of my free time playing mobile games, where I can have fun
        and challenge myself.

        Aside from entertainment and gaming, I enjoy playing volleyball.
        It gives me an opportunity to stay active, develop my skills,
        and experience the importance of teamwork.

        I believe that every experience is an opportunity to learn,
        improve, and discover something new.
        """)

    st.write("")
    st.markdown('<div class="section-tag">/// PERSONAL DETAILS</div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-label">FULL NAME</div>
            <div class="stat-value">Steve V. Linaza</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-label">CURRENT COLLEGE</div>
            <div class="stat-value">NEMSU</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-tag">/// EDUCATIONAL BACKGROUND</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">MY ACADEMIC JOURNEY.</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="education-card highschool">
        <div class="education-level">01 / SENIOR HIGH SCHOOL</div>
        <div class="education-school">Lingig National High School</div>
        <div class="education-description">
            My senior high school years at Lingig National High School
            were an important part of my academic journey. This stage
            helped me strengthen my foundation in different subjects,
            develop my study habits, and gain knowledge and experiences
            that prepared me for college. It also helped me become more
            responsible and ready to face new academic challenges.
        </div>
    </div>

    <div class="education-card college">
        <div class="education-level">02 / COLLEGE</div>
        <div class="education-school">
            North Eastern Mindanao State University (NEMSU)
        </div>
        <div class="education-description">
            I am continuing my educational journey at North Eastern
            Mindanao State University. College gives me the opportunity
            to expand my knowledge, improve my skills, and experience
            new challenges as I prepare for my future career. I look
            forward to learning more, developing my abilities, and
            making the most of the opportunities available to me.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ================= DRAMAS =================
elif page == "DRAMAS":

    st.markdown('<div class="section-tag">/// 02 — ENTERTAINMENT</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">EVERY STORY<br>HAS A WORLD.</div>',
                unsafe_allow_html=True)

    left, right = st.columns(2, gap="large")

    with left:
        show_image("dramas.jpg", "Stories, characters, and memorable moments")

    with right:
        st.markdown("""
        ### Watching Dramas

        Watching dramas is one of the ways I enjoy spending my free time.
        I like following different stories, understanding the characters,
        and seeing how each episode develops.

        Dramas can bring different emotions and perspectives.
        Some are exciting, some are funny, and others can be inspiring.
        They make entertainment more enjoyable because every story
        has something different to offer.
        """)

        st.markdown("""
        <div class="hero-panel">
            <div class="hero-panel-label">MY ENTERTAINMENT CORNER</div>
            <div class="hero-panel-title">ONE EPISODE<br>AT A TIME.</div>
        </div>
        """, unsafe_allow_html=True)


# ================= GAMING =================
elif page == "GAMING":

    st.markdown('<div class="section-tag">/// 03 — DIGITAL ENTERTAINMENT</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">GAME ON.<br>LEVEL UP.</div>',
                unsafe_allow_html=True)

    left, right = st.columns([0.9, 1.1], gap="large")

    with left:
        show_image("gaming.jpg", "Mobile gaming and digital entertainment")

    with right:
        st.markdown("""
        ### Playing Mobile Games

        Mobile gaming is one of my favorite ways to relax and enjoy
        my spare time. I like games that challenge my decisions,
        improve my strategies, and keep me entertained.

        Gaming can also develop useful skills such as quick thinking,
        patience, focus, and cooperation when playing with others.

        For me, it is not only about winning. It is also about enjoying
        the experience and learning something along the way.
        """)

    st.write("")
    st.markdown("### Skills that gaming can develop")

    a, b, c = st.columns(3)

    for col, title, description in [
        (a, "STRATEGY", "Planning actions and making smart decisions."),
        (b, "FOCUS", "Staying attentive and responding to challenges."),
        (c, "TEAMWORK", "Communicating and cooperating with teammates.")
    ]:
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-card-title">{title}</div>
                <div class="feature-card-text">{description}</div>
            </div>
            """, unsafe_allow_html=True)


# ================= VOLLEYBALL =================
elif page == "VOLLEYBALL":

    st.markdown('<div class="section-tag">/// 04 — SPORTS & ACTIVITY</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">PLAY HARD.<br>STAY ACTIVE.</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        show_image("volleyball.jpg", "Volleyball — teamwork, movement, and energy")

    with right:
        st.markdown("""
        ### Playing Volleyball

        Volleyball is an activity I enjoy because it combines
        physical movement, coordination, communication, and teamwork.

        Playing the sport gives me an opportunity to stay active
        while improving my abilities and learning how to work
        together with others.

        Every rally is a chance to improve, and every game brings
        a new experience.
        """)

    st.write("")
    x, y = st.columns(2)

    with x:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-card-title">TEAMWORK</div>
            <div class="feature-card-text">
                Working together and supporting teammates toward a common goal.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with y:
        st.markdown("""
        <div class="feature-card orange">
            <div class="feature-card-title">DISCIPLINE</div>
            <div class="feature-card-text">
                Practicing consistently and learning from every experience.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ================= ENGINEERING =================
elif page == "ENGINEERING":

    st.markdown('<div class="section-tag">/// 05 — STEM & INNOVATION</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">THINK. DESIGN.<br>INNOVATE.</div>',
                unsafe_allow_html=True)

    left, right = st.columns(2, gap="large")

    with left:
        show_image("engineering.jpg", "Technology, machines, and engineering")

    with right:
        st.markdown("""
        ### Exploring Mechanical Engineering

        Engineering connects science, mathematics, creativity,
        and practical problem-solving.

        Mechanical Engineering focuses on the design, development,
        and operation of machines and mechanical systems. It involves
        understanding motion, energy, materials, and how things work.

        Exploring engineering helps build an appreciation for
        innovation and the technology used in everyday life.
        """)

    st.write("")
    st.markdown('<div class="section-tag">/// ENGINEERING CONCEPTS</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">THE BUILDING BLOCKS.</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    for col, number, title, description in [
        (c1, "01 / MECHANICS", "MOTION & FORCE",
         "Understanding how objects move and how forces affect mechanical systems."),
        (c2, "02 / DESIGN", "MACHINES",
         "Exploring how machines and mechanisms are designed to perform useful tasks."),
        (c3, "03 / INNOVATION", "TECHNOLOGY",
         "Discovering how engineering contributes to modern tools and technology.")
    ]:
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-card-number">{number}</div>
                <div class="feature-card-title">{title}</div>
                <div class="feature-card-text">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    **Engineering mindset:** Stay curious, ask questions,
    understand problems, and keep looking for better solutions.
    """)


# ================= FOOTER =================
st.markdown("""
<div class="footer">
    <div>STEVE V. LINAZA</div>
    <div>PERSONAL PORTFOLIO / 2026</div>
</div>
""", unsafe_allow_html=True)
