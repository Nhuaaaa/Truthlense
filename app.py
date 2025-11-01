import streamlit as st
from sentiment import analyze_sentiment
from bias import detect_bias
from summarize import summarize_text

st.set_page_config(page_title="TruthLens.AI", layout="centered")
st.title("🕵️ TruthLens.AI — Détecteur de biais médiatique")

st.markdown("Collez un article ou un post ci-dessous pour analyser son **sentiment**, son **biais politique**, et obtenir un **résumé neutre**.")

text_input = st.text_area("📝 Texte à analyser", height=200)

if st.button("Analyser"):
    if text_input.strip() == "":
        st.warning("Veuillez entrer un texte.")
    else:
        with st.spinner("Analyse en cours..."):
            sentiment, sentiment_score = analyze_sentiment(text_input)
            bias, bias_score, bias_position = detect_bias(text_input)
            summary = summarize_text(text_input)

        st.subheader("📊 Résultats de l'analyse")
        st.markdown(f"**Sentiment** : {sentiment} ({sentiment_score:.2f})")
        st.markdown(f"**Biais politique** : {bias} ({bias_score:.2f})")
        st.progress(bias_position)
        st.markdown("**Résumé neutre** :")
        st.success(summary)