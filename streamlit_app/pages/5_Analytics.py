import streamlit as st
import pandas as pd

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    ROOT / "datasets" / "processed" / "final_dataset.csv"
)

st.title("📈 Analytics")

st.subheader(
    "Mood Distribution"
)

st.bar_chart(
    df['predicted_mood']
    .value_counts()
)

st.subheader(
    "Genre Distribution"
)

st.bar_chart(
    df['track_genre']
    .value_counts()
    .head(20)
)

st.subheader(
    "Popularity Distribution"
)

st.line_chart(
    df['popularity']
)