import asyncio
import aiohttp
import sqlite3
from datetime import datetime

BASE_URL = "http://quotes.toscrape.com/page/{}/"
TOTAL_PAGES = 10
DB = "database.db"

def page_exists(url):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM raw_pages WHERE url=?", (url,))
    exists = cur.fetchone() is not None
    conn.close()
    return exists

def save_page(url, html):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO raw_pages (url, html) VALUES (?, ?)", (url, html))
    conn.commit()
    conn.close()

async def fetch(session, url):
    async with session.get(url) as resp:
        return await resp.text()

async def scrape_page(session, page):
    url = BASE_URL.format(page)
    if not page_exists(url):
        html = await fetch(session, url)
        save_page(url, html)
        print("Saved:", url)

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [scrape_page(session, i) for i in range(1, TOTAL_PAGES+1)]
        await asyncio.gather(*tasks)

asyncio.run(main())
