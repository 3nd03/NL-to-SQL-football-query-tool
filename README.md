# NL-to-SQL Football Query Tool

Ask questions about European football in plain English. The tool generates SQL, runs it against a real database, and returns results — no SQL knowledge required.

Built to replicate the kind of internal data tool a non-technical stakeholder would use to query a live database without going through a data analyst.

![Demo](assets/demo_results.png)

<details>
<summary>View generated SQL</summary>

![SQL](assets/demo_sql.png)

</details>

---

## Stack

- **Backend:** FastAPI
- **Frontend:** Streamlit
- **LLM:** Anthropic API (claude-sonnet-4-6)
- **Database:** European Football Database (SQLite) — 11 leagues, seasons 2008–2016
- **Other:** pandas, python-dotenv

---

## How it works

1. User submits a natural language question via the Streamlit UI
2. FastAPI receives the question and calls the Anthropic API with the database schema as context
3. The model generates a valid SQLite query
4. The query runs against the local database
5. Results are returned as a table alongside the generated SQL

---

## Project structure

```
├── main.py          # FastAPI app — POST /query endpoint
├── database.py      # SQLite connection and query runner
├── schema.py        # Database schema string fed to the LLM as context
├── llm.py           # LLM call and SQL extraction
├── frontend.py      # Streamlit UI
├── requirements.txt
└── .env             # API key (not committed)
```

---

## Setup

**1. Clone the repo and install dependencies**
```bash
pip install -r requirements.txt
```

**2. Download the database**

Download the [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer) from Kaggle. Extract the zip and place `database.sqlite` in the project root.

**3. Add your API key**

Create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=your_key_here
```

**4. Run**

Open two terminals:
```bash
# Terminal 1 — backend
python -m uvicorn main:app --reload

# Terminal 2 — frontend
python -m streamlit run frontend.py
```

Streamlit opens automatically at `http://localhost:8501`.

---

## Data coverage

- 11 European leagues: England, Spain, Germany, France, Italy, Belgium, Portugal, Netherlands, Poland, Scotland, Switzerland
- Seasons 2008/2009 through 2015/2016
- 25,000+ matches, 11,000+ players, FIFA-style player and team ratings

---

## Example questions

- Which team scored the most goals in the 2015/2016 season?
- What was Barcelona's best season by points?
- Who are the top 5 players by overall rating?
- Did Cristiano Ronaldo perform better at Manchester United or Real Madrid?
- Which league had the highest average goals per match in 2014/2015?
- What is Lionel Messi's dribbling rating?
