import streamlit as st

from src.agents import run_esg_ai
from src.rag import load_knowledge, build_index, retrieve

st.title("🌍 AI ESG & Sustainability Intelligence Platform")

query = st.text_input("Ask ESG Insight")

if st.button("Analyze ESG Data"):

    df, prediction, risk, explanation = run_esg_ai()

    st.subheader("📊 ESG Dataset")
    st.dataframe(df)

    st.subheader("📈 Carbon Emission Forecast")
    st.write(f"Predicted Carbon Emission Next Month: {prediction:.2f}")

    st.subheader("⚠️ ESG Risk Detection")
    st.write(risk)

    st.subheader("🧠 Explainable AI Insight")
    st.write(explanation)

    st.line_chart(df.set_index("month")["carbon_emission"])

    # RAG
    docs = load_knowledge()
    index = build_index(docs)

    if query:

        insights = retrieve(query, docs, index)

        st.subheader("🔎 ESG Insights")

        for i in insights:
            st.write(i)