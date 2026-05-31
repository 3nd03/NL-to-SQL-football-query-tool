import requests
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Football Q&A", page_icon="⚽", layout="centered")

API_URL = "http://localhost:8000/query"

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
            response = requests.post(API_URL, json={"question": question}, timeout=60)
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the backend. Make sure the FastAPI server is running.")
            st.stop()

    if response.status_code == 200:
        data = response.json()

        with st.expander("Generated SQL", expanded=True):
            st.code(data["sql"], language="sql")

        st.subheader("Results")
        if data["results"]:
            df = pd.DataFrame(data["results"])
            st.caption(f"{len(df)} row{'s' if len(df) != 1 else ''} returned")
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Query ran successfully but returned no results. Try broadening your question.")

    elif response.status_code == 422:
        st.warning("This question cannot be answered from the football database. Try asking about matches, players, teams, or leagues.")
    elif response.status_code == 400:
        st.error("The generated SQL was invalid. This can happen with very complex questions — try breaking it into a simpler one.")
    elif response.status_code == 500:
        st.error("API error. Check that your ANTHROPIC_API_KEY is set correctly in the .env file.")
    else:
        st.error(f"Unexpected error ({response.status_code}).")
