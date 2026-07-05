import streamlit as st
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    ROOT / "datasets" / "processed" / "final_dataset.csv"
)

st.title("🎵 AI Mood Playlist Generator")

mood = st.selectbox(
    "Select Mood",
    sorted(
        df['predicted_mood'].unique()
    )
)

songs = st.slider(
    "Number of Songs",
    5,
    25,
    10
)

if st.button("Generate Playlist"):

    playlist = df[
        df['predicted_mood']==mood
    ][[
        'track_name',
        'artists',
        'track_genre',
        'popularity'
    ]].sample(songs)

    st.success(
        f"{songs} songs generated"
    )

    st.dataframe(
        playlist,
        use_container_width=True
    )