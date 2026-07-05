import streamlit as st
import pandas as pd
import joblib

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    ROOT / "datasets" / "processed" / "final_dataset.csv"
)

model = joblib.load(
    ROOT / "models" / "recommender.pkl"
)

scaler = joblib.load(
    ROOT / "models" / "recommender_scaler.pkl"
)

features = [

    'danceability',
    'energy',
    'valence',
    'tempo',
    'acousticness',
    'instrumentalness',
    'liveness',
    'speechiness',
    'popularity'
]

X = scaler.transform(
    df[features]
)

st.title("❤️ Song Recommendation")

song = st.selectbox(

    "Choose Song",

    sorted(
        df['track_name']
        .unique()
    )
)

if st.button("Recommend"):

    idx = df[
        df['track_name']==song
    ].index[0]

    distances,indices = model.kneighbors(
        [X[idx]]
    )

    result = df.iloc[
        indices[0][1:]
    ][[
        'track_name',
        'artists',
        'track_genre',
        'predicted_mood'
    ]]

    st.dataframe(result)