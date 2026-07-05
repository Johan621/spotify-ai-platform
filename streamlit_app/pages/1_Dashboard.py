import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    ROOT / "datasets" / "processed" / "final_dataset.csv"
)

st.title("🎵 Spotify AI Dashboard")

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Songs",
    f"{len(df):,}"
)

col2.metric(
    "Artists",
    f"{df['artists'].nunique():,}"
)

col3.metric(
    "Genres",
    f"{df['track_genre'].nunique()}"
)

col4.metric(
    "Mood Clusters",
    f"{df['cluster'].nunique()}"
)

st.divider()

col1,col2 = st.columns(2)

with col1:

    mood = (
        df['predicted_mood']
        .value_counts()
        .reset_index()
    )

    fig = px.pie(
        mood,
        names='predicted_mood',
        values='count',
        title='Mood Distribution'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    genre = (
        df['track_genre']
        .value_counts()
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        genre,
        x='track_genre',
        y='count',
        title='Top Genres'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )