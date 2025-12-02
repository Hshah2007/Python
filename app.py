import streamlit as st

st.set_page_config(
    page_title="Epic Games Demo",
    page_icon="🎮",
    layout="wide"
)

# --- HERO SECTION ---
with st.container():
    st.markdown(
        """
        <h1 style="text-align:center; font-size:60px; margin-bottom:0;">
            EPIC GAMES — Demo Store
        </h1>
        <p style="text-align:center; font-size:20px; color:#aaaaaa;">
            Discover. Download. Play.
        </p>
        """,
        unsafe_allow_html=True
    )

# --- FEATURED GAME ---
st.markdown("---")
col1, col2 = st.columns([1.2, 1])

with col1:
    st.image(
        "https://cdn2.unrealengine.com/fortnite-chapter5-keyart-1920x1080-c4ed5059b1da.jpg",
        use_column_width=True,
    )

with col2:
    st.subheader("Fortnite")
    st.write("Drop into a modern Battle Royale packed with new features, skins, and events.")
    st.write("⭐ **Free to Play**")
    if st.button("Get the Game"):
        st.success("Added to Library!")

# --- GAME LIST SECTION ---
st.markdown("## 🎮 Popular Games")
games = [
    {
        "name": "Rocket League",
        "desc": "High-powered hybrid of arcade-style soccer and vehicular mayhem.",
        "img": "https://cdn2.unrealengine.com/rl-home-1920x1080-1920x1080-8e6c58e387cc.jpg"
    },
    {
        "name": "Alan Wake 2",
        "desc": "A psychological survival horror experience.",
        "img": "https://cdn2.unrealengine.com/awg2-alan-wake-2-16x9-1920x1080-f8fd8087d0c7.jpg"
    },
    {
        "name": "Fall Guys",
        "desc": "A cheerful chaotic multiplayer party game.",
        "img": "https://cdn2.unrealengine.com/fg-epic-bg-1920x1080-bdf6a8ce28ed.jpg"
    }
]

cols = st.columns(3)
for col, game in zip(cols, games):
    with col:
        st.image(game["img"])
        st.write(f"### {game['name']}")
        st.caption(game["desc"])
        st.button(f"Add {game['name']} to Library", key=game["name"])

# --- FOOTER ---
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Epic Games Demo — Streamlit Example</p>",
    unsafe_allow_html=True
)
