import sqlite3
from bs4 import BeautifulSoup
from datetime import datetime

DB = "database.db"

conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.execute("SELECT url, html FROM raw_pages")
rows = cur.fetchall()

for url, html in rows:
    soup = BeautifulSoup(html, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = ",".join(tag.get_text() for tag in q.find_all("a", class_="tag"))

        cur.execute("""
            INSERT OR IGNORE INTO quotes (quote, author, tags, source_url, scraped_at)
            VALUES (?, ?, ?, ?, ?)
        """, (text, author, tags, url, datetime.utcnow()))

conn.commit()
conn.close()
print("Parsing complete with deduplication.")
