import streamlit as st

st.set_page_config(
    page_title="Spotify AI",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Spotify AI Platform")

st.markdown("""
### Features

✅ Mood Playlist Generator

✅ Skip Prediction System

✅ Song Recommendation Engine

✅ Spotify Analytics Dashboard
""")

st.image(
    "https://storage.googleapis.com/pr-newsroom-wp/1/2018/11/Spotify_Logo_RGB_Green.png",
    width=250
)

st.success("Select a module from the sidebar.")