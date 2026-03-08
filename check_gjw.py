#!/usr/bin/env python3

import asyncio
from playwright.async_api import async_playwright
import subprocess
import os

CHANNEL_URL = "https://www.ganjingworld.com/vi-VN/channel/1g1tvr6oavu1x93V6gCsqPrBB1ib0c"

DOWNLOAD_DIR = "/Users/macpro/Library/CloudStorage/Dropbox/MeMac12"
ARCHIVE_FILE = os.path.join(DOWNLOAD_DIR, "archive.txt")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

async def get_video_links():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(CHANNEL_URL, timeout=60000)
        await page.wait_for_timeout(6000)

        links = await page.eval_on_selector_all(
            "a[href*='/video/']",
            "elements => elements.map(el => el.href)"
        )

        await browser.close()
        return list(set(links))

def download_video(url):
    subprocess.run([
        "/usr/local/bin/yt-dlp",
        "--ignore-errors",
        "--download-archive", ARCHIVE_FILE,
        "-f", "bestaudio",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "0",
        "-o", f"{DOWNLOAD_DIR}/%(upload_date)s - %(title)s.%(ext)s",
        url
    ])

async def main():
    links = await get_video_links()
    for link in links:
        download_video(link)

if __name__ == "__main__":
    asyncio.run(main())
