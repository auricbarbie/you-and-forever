import streamlit as st

PASSWORD = "ILoveYouForever"

# ---------- Password protection ----------
st.session_state.setdefault("authenticated", False)

if not st.session_state.authenticated:
    st.title("💖 A little surprise")
    st.write("This space is just for us. HAPPY VALENTINES DAY")

    password_input = st.text_input(
        "Enter the secret word",
        type="password"
    )

    if password_input == PASSWORD:
        st.session_state.authenticated = True
        st.rerun()
    elif password_input:
        st.error("Hmm… that’s not it 🤍")

    st.stop()

# ---------- Page setup ----------
st.set_page_config(
    page_title="Our Little Forever",
    page_icon="❤️",
    layout="centered"
)

# ---------- Custom CSS for romance ----------
st.markdown("""
<style>
body {
    background-color: #fff5f8;
}
.main {
    background-color: #fff5f8;
}
h1, h2, h3 {
    text-align: center;
    color: #c9184a;
}
.heart {
    animation: float 3s ease-in-out infinite;
    font-size: 24px;
    text-align: center;
}
@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
    100% { transform: translateY(0px); }
}
.card {
    background-color: white;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.markdown("<div class='heart'>❤️ ❤️ ❤️</div>", unsafe_allow_html=True)
st.title("Our Little Forever Album")
st.markdown("<div class='heart'>💌 Made with love, just for you 💌</div>", unsafe_allow_html=True)

st.write("")

# ---------- Navigation ----------
section = st.radio(
    "Choose a chapter 💖",
    [
        "What I Love About You",
        "My Love Letter",
        "Our Memories (Album)",
        "A Video Message"
    ],
    horizontal=True
)

st.write("")

# ---------- Section: What I Love About Him ----------
if section == "What I Love About You":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("All the little things (and big ones too)")

    loves = [
        "Your voice – it calms me",
        "Your supportiveness",
        "Your patience",
        "Your passion",
        "Your Loylty",
        "Your litle gestures",
        "Your reassuring nature",
        "Your veins",
        "Your red pants",
        "Your arms",
        "Your humor",
        "Your height",
        "Your energy",
        "Your goofiness",
        "Your loving heart",
        "Your dominance",
        "Your consideration",
        
        "I JUST LOVE YOU MAYN"

    ]

    for love in loves:
        st.write("❤️ " + love)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Section: Love Letter ----------
elif section == "My Love Letter":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("For You, With All My Heart")

    st.write("""
    **Molo Sthandwa Sam.**

    Before you, I found it so hard to express myself. I still do, but I try for you.  
    Not that I’m forced to — but because I want to.

    I wanted to take a moment to put my feelings into words, because sometimes messages
    don’t fully capture what I mean.

    My love… **Ndiyakuthanda from the moon and back.**  
    As cliché as that might sound, it’s very true.

    I am so grateful to have you in my life. Thank you for making me feel seen, loved,
    catered to, and safe in every way.

    Never did I imagine that I would find a man whose flame burns with the same intensity
    as my own — whose passion mirrors mine so perfectly.

    Being with you, even across the distance, is something I truly value.
    You matter to me deeply, and I want you to always feel secure in that.

    Being with you has reminded me what it means to care for
    someone intentionally.

    Baby, please know that my commitment to us is real.
    I would never want to hurt you or make you feel unimportant.

    I choose you.
    I care about you.
    I am here — emotionally, mentally, and wholeheartedly —
    even when circumstances keep us apart.

    I hope you always feel supported, appreciated, and wanted by me.
    I believe in us, and I’m willing to grow with you, communicate honestly,
    and continue building something meaningful together.

    With all my love,
    Bomi
    """)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Section: Photo Album ----------
elif section == "Our Memories (Album)":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("I can’t wait to make more memories with you 📸")

    uploaded_images = st.file_uploader(
        "Upload our pictures here ❤️",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    if uploaded_images:
        for img in uploaded_images:
            st.image(img, use_column_width=True)
    else:
        st.write("No pictures yet — but so many memories waiting to be made 💞")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Section: Video Message ----------
elif section == "A Video Message":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("Post your vlogs here to keep me updated, I'll try to do the same. 🎥")

    video_file = st.file_uploader(
        "Upload anything really... Let's make each pther's day.",
        type=["mp4", "mov", "avi"]
    )

    if video_file:
        st.video(video_file)
    else:
        st.write("This space is waiting for your voice and your smile 💗")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("<div class='heart'>❤️ ❤️ ❤️ ❤️ ❤️</div>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#c9184a;'>You are deeply loved.</p>",
    unsafe_allow_html=True
)
