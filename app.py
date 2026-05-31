import pandas as pd
import streamlit as st
from llm import generate_sql
from database import run_query

st.set_page_config(page_title="Football Q&A", page_icon="⚽", layout="centered")

st.title("⚽ Football Database Q&A")
st.caption("Ask questions about the European Football Database in plain English.")

with st.expander("What can I ask?"):
    st.markdown("""
**Database:** European Football Database — 11 leagues across England, Spain, Germany, France, Italy and more. Covers seasons 2008/2009 to 2015/2016.

**Available data:**
- **Matches** — results, goals scored, home/away breakdown, per season and league
- **Teams** — full season records: wins, draws, losses, points, goal difference
- **Players** — names, height, weight, FIFA ratings (overall, potential, 40+ individual attributes)
- **Leagues & Countries** — filter by competition or country

**Example questions:**
- Which team scored the most goals in the 2015/2016 season?
- What was Barcelona's best season by points?
- Who are the top 5 players by overall rating?
- Did Cristiano Ronaldo perform better at Manchester United or Real Madrid?
- Which league had the highest average goals per match in 2014/2015?
- What is Lionel Messi's dribbling rating?
""")

with st.form("query_form"):
    question = st.text_input(
        "Your question",
        placeholder="Which team scored the most goals in the 2015/2016 season?",
    )
    submitted = st.form_submit_button("Ask", use_container_width=True)

if submitted and question:
    with st.spinner("Generating SQL and running query..."):
        try:
            sql = generate_sql(question)
        except ValueError as e:
            st.warning(str(e))
            st.stop()
        except Exception as e:
            st.error(f"API error. Check that your ANTHROPIC_API_KEY is configured correctly.")
            st.stop()

        try:
            df = run_query(sql)
        except Exception as e:
            st.error("The generated SQL was invalid. This can happen with very complex questions — try breaking it into a simpler one.")
            with st.expander("Generated SQL (failed)", expanded=True):
                st.code(sql, language="sql")
            st.stop()

    with st.expander("Generated SQL", expanded=True):
        st.code(sql, language="sql")

    st.subheader("Results")
    if not df.empty:
        st.caption(f"{len(df)} row{'s' if len(df) != 1 else ''} returned")
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("Query ran successfully but returned no results. Try broadening your question.")
