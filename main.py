from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import sqlite3
import subprocess

app = FastAPI()
templates = Jinja2Templates(directory="templates")
DB = "database.db"


def query(q, params=()):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(q, params)
    rows = cur.fetchall()
    conn.close()
    return rows


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, search: str = ""):
    total = query("SELECT COUNT(*) FROM quotes")[0][0]
    authors = query("""
        SELECT author, COUNT(*) 
        FROM quotes 
        GROUP BY author 
        ORDER BY COUNT(*) DESC 
        LIMIT 5
    """)

    if search:
        term = f"%{search.lower()}%"
        quotes = query("""
            SELECT quote, author, tags 
            FROM quotes
            WHERE LOWER(quote) LIKE ?
               OR LOWER(author) LIKE ?
               OR LOWER(tags) LIKE ?
            ORDER BY id DESC
            LIMIT 20
        """, (term, term, term))
    else:
        quotes = query("SELECT quote, author, tags FROM quotes ORDER BY id DESC LIMIT 20")

    return templates.TemplateResponse("index.html", {
        "request": request,
        "total": total,
        "authors": authors,
        "quotes": quotes,
        "search": search
    })


@app.post("/run-pipeline")
def run_pipeline():
    subprocess.run(["python", "scraper.py"])
    subprocess.run(["python", "parser.py"])
    return RedirectResponse("/", status_code=303)
