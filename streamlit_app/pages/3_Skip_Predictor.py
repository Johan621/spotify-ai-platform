import streamlit as st
import joblib
import pandas as pd

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

model = joblib.load(
    ROOT / "models" / "skip_predictor.pkl"
)

st.title("⏭️ Skip Prediction")

popularity = st.slider(
    "Popularity",
    0,
    100,
    50
)

danceability = st.slider(
    "Danceability",
    0.0,
    1.0,
    0.5
)

energy = st.slider(
    "Energy",
    0.0,
    1.0,
    0.5
)

valence = st.slider(
    "Valence",
    0.0,
    1.0,
    0.5
)

tempo = st.slider(
    "Tempo",
    50,
    250,
    120
)

acousticness = st.slider(
    "Acousticness",
    0.0,
    1.0,
    0.5
)

liveness = st.slider(
    "Liveness",
    0.0,
    1.0,
    0.5
)

duration = st.slider(
    "Duration",
    1.0,
    10.0,
    3.5
)

cluster = st.slider(
    "Mood Cluster",
    0,
    5,
    1
)

if st.button("Predict"):

    X = [[
        popularity,
        danceability,
        energy,
        valence,
        tempo,
        acousticness,
        liveness,
        duration,
        cluster
    ]]

    pred = model.predict(X)[0]

    prob = model.predict_proba(X)[0][1]

    if pred == 1:
        st.error(
            f"Skip Probability: {prob:.2%}"
        )
    else:
        st.success(
            f"Listen Probability: {(1-prob):.2%}"
        )

st.subheader(
    "Prediction Explanation"
)

st.write(
    f"Popularity : {popularity}"
)

st.write(
    f"Energy : {energy}"
)

st.write(
    f"Danceability : {danceability}"
)

st.write(
    f"Duration : {duration}"
)