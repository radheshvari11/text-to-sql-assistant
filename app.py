"""Streamlit app: ask questions in English, get SQL, table and chart."""
import pandas as pd
import plotly.express as px
import streamlit as st

from sql_generator import answer_question

st.set_page_config(page_title="Text-to-SQL Data Assistant", layout="wide")
st.title("Text-to-SQL Data Assistant")
st.caption("Ask a business question in plain English. Gemini writes the SQL and runs it on the Olist e-commerce data.")

EXAMPLES = [
    "What are the top 5 product categories by number of orders?",
    "How many orders were placed each month?",
    "Which 10 cities have the most customers?",
    "What is the average review score?",
]

with st.expander("Example questions"):
    for q in EXAMPLES:
        st.write("•", q)

question = st.text_input("Your question")

if st.button("Ask", type="primary") and question.strip():
    with st.spinner("Thinking..."):
        try:
            result = answer_question(question)
        except Exception as e:
            st.error(str(e))
            st.stop()

    st.subheader("Generated SQL")
    st.code(result["sql"], language="sql")

    if result["error"]:
        st.error(result["error"])
    else:
        df = result["df"]
        st.subheader("Result")
        st.dataframe(df, use_container_width=True)

        # Simple auto-chart: one text/category column + one numeric column
        if df.shape[1] == 2 and len(df) > 1 and pd.api.types.is_numeric_dtype(df.iloc[:, 1]):
            fig = px.bar(df, x=df.columns[0], y=df.columns[1])
            st.plotly_chart(fig, use_container_width=True)
