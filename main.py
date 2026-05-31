import json
import sqlite3
import anthropic
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from llm import generate_sql
from database import run_query

app = FastAPI(
    title="NL-to-SQL Football API",
    description="Natural language to SQL query engine for the European Football Database.",
    version="1.0.0",
)


class QueryRequest(BaseModel):
    question: str = Field(min_length=1)


@app.post("/query")
def query(request: QueryRequest):
    try:
        sql = generate_sql(request.question)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except anthropic.APIError as e:
        raise HTTPException(status_code=500, detail=f"LLM error: {e}")

    try:
        df = run_query(sql)
    except (sqlite3.OperationalError, pd.errors.DatabaseError) as e:
        raise HTTPException(status_code=400, detail=f"Invalid SQL: {e}")

    # pandas to_json handles NaN → null correctly; to_dict does not
    results = json.loads(df.to_json(orient="records"))

    return {"sql": sql, "results": results}
