import streamlit as st
import pandas as pd

st.title(
    "🤖 Model Performance"
)

metrics = pd.DataFrame({

'Model':[
'KMeans',
'Random Forest',
'Recommender'
],

'Metric':[
'Silhouette Score',
'ROC AUC',
'Nearest Neighbors'
],

'Score':[
0.20,
0.999,
'Top 10'
]

})

st.dataframe(
    metrics,
    use_container_width=True
)

st.metric(
    "Skip Prediction Accuracy",
    "99%"
)

st.metric(
    "ROC AUC",
    "0.999"
)