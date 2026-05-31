import re
import os
import anthropic
from dotenv import load_dotenv
from schema import SCHEMA

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = f"""You are a SQL expert. Convert natural language questions into valid SQLite queries.

{SCHEMA}

Rules:
- Return ONLY the raw SQL query. No explanation, no markdown, no code blocks.
- Add LIMIT 20 unless the question explicitly requests all rows or uses aggregation (COUNT, SUM, AVG, etc.).
- SQLite syntax only.
- Critical join keys: Match.home_team_api_id / away_team_api_id join to Team.team_api_id (not Team.id).
- Critical join keys: Match.home_player_1..11 / away_player_1..11 join to Player.player_api_id (not Player.id).
- Player_Attributes and Team_Attributes have multiple rows per player/team (one per date). To get the latest snapshot, JOIN to a derived table: JOIN (SELECT player_api_id, MAX(date) AS max_date FROM Player_Attributes GROUP BY player_api_id) latest ON pa.player_api_id = latest.player_api_id AND pa.date = latest.max_date. Never use a correlated subquery for this — it is too slow.
- When filtering by team name or player name, always use LIKE with wildcards (e.g. team_long_name LIKE '%Real Madrid%') instead of exact equality. Names in the database may include extra words like 'CF', 'FC', 'United'.
- Never name a CTE the same as an existing table. Forbidden CTE names: Player, Team, Match, League, Country, Player_Attributes, Team_Attributes. Use prefixes like target_, base_, or filtered_ instead (e.g. target_player, base_team).
- To compare a player's performance across clubs, use date ranges in Player_Attributes (e.g. WHERE date < '2009-07-01'). Never use Match lineup columns (home_player_1..11, away_player_1..11) to determine club membership — those queries are too large.
- If the question cannot be answered from this database, return exactly: CANNOT_ANSWER"""


def generate_sql(question: str) -> str:
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        temperature=0,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": question}],
    )
    raw = message.content[0].text.strip()
    sql = _extract_sql(raw)
    if sql == "CANNOT_ANSWER":
        raise ValueError("Question cannot be answered from this database.")
    return sql


def _extract_sql(text: str) -> str:
    match = re.search(r"```(?:sql)?\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()


if __name__ == "__main__":
    from database import run_query

    questions = [
        "Which team scored the most home goals in the 2015/2016 season?",
        "Who are the top 5 players by overall rating?",
        "How many matches were played in the English Premier League?",
        "What is the average height of players in the database?",
    ]

    for question in questions:
        print(f"\nQ: {question}")
        sql = generate_sql(question)
        print(f"SQL:\n{sql}")
        try:
            result = run_query(sql)
            print(result.to_string(index=False))
        except Exception as e:
            print(f"Error: {e}")
