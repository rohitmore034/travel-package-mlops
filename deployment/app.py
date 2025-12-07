
import streamlit as st
import pandas as pd
from huggingface_hub import hf_hub_download
import skops.io as skops

st.title("Visit With Us — Wellness Tourism Purchase Prediction (XGBoost)")

st.markdown("Upload a CSV with the same feature columns used for training (no ProdTaken).")

uploaded = st.file_uploader("Upload CSV", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded)
    st.write("First rows of uploaded data:")
    st.dataframe(df.head())

    # download model from HF
    model_file = hf_hub_download(repo_id="rohitmore/travel-package-model-repo", filename="model/best_model.skops")
    model = skops.load(model_file)

    preds = model.predict(df)
    df['predicted_ProdTaken'] = preds
    st.write("Predictions:")
    st.dataframe(df)
else:
    st.info("Please upload a CSV to get predictions.")
