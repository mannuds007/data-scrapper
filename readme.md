
# 📊 Quotes Scraping Pipeline

A small end-to-end data pipeline that scrapes website data, processes it, stores it in a database, and shows insights on a web dashboard.

Built with **FastAPI** and **SQLite**.

---

## 🚀 What This Project Does

* Scrapes quotes from a website
* Stores raw HTML data
* Parses and cleans structured data
* Prevents duplicate records
* Displays results in a dashboard

---

## ▶ How to Run

```bash
pip install fastapi uvicorn aiohttp beautifulsoup4 jinja2 sqlalchemy
python db_setup.py
uvicorn main:app --reload
```

Open: **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

Click **“Run Scraper”** to fetch and process data.

---

## ⚙️ How It Works (Pipeline)

```
Scraper  →  Raw Table  →  Parser  →  Clean Table  →  Dashboard
            (raw_pages)           (quotes)
```

### 🧱 Data Layers

| Layer        | Table       | Purpose                                             |
| ------------ | ----------- | --------------------------------------------------- |
| Raw          | `raw_pages` | Stores full HTML of each scraped page               |
| Clean (Mart) | `quotes`    | Structured, deduplicated data used by the dashboard |
