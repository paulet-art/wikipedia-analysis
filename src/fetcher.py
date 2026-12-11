import gzip
import json
import re
import time
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

from config import USER_AGENT, TIMEZONE

session = requests.Session()
session.headers["User-Agent"] = USER_AGENT

_robots = {}


def allowed(url):
    parts = urlparse(url)
    root = f"{parts.scheme}://{parts.netloc}"
    if root not in _robots:
        parser = RobotFileParser()
        for attempt in range(3):
            try:
                r = session.get(root + "/robots.txt", timeout=(30, 60))
                break
            except (requests.ConnectionError, requests.Timeout):
                if attempt == 2:
                    raise
                time.sleep(10)
        if r.status_code in (401, 403):
            parser.disallow_all = True
        elif r.status_code >= 400:
            parser.allow_all = True
        else:
            parser.parse(r.text.splitlines())
        _robots[root] = parser
    return _robots[root].can_fetch(USER_AGENT, url)


def fetch(url, pause=1.0, **kwargs):
    if not allowed(url):
        raise PermissionError(f"robots.txt does not allow {url}")
    for attempt in range(3):
        try:
            response = session.get(url, timeout=(30, 180), **kwargs)
            break
        except (requests.ConnectionError, requests.Timeout) as error:
            print("Retry", attempt + 1, "after:", type(error).__name__)
            if attempt == 2:
                raise
            time.sleep(5)
    response.raise_for_status()
    time.sleep(pause)
    return response


def save_raw(source, name, payload, root="data/bronze"):
    now = datetime.now(ZoneInfo(TIMEZONE))
    folder = Path(root) / f"source={source}" / f"ingest_date={now.date()}"
    folder.mkdir(parents=True, exist_ok=True)
    record = {"collected_at": now.isoformat(), "payload": payload}
    path = folder / f"{name}.json.gz"
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(record, f)
    return path


def lead_and_categories(html):
    soup = BeautifulSoup(html, "html.parser")
    body = soup.select_one("div.mw-parser-output")
    lead = ""
    if body is not None:
        for p in body.find_all("p"):
            if p.find_parent("table"):
                continue
            text = re.sub(r"\s+([.,;:)])", r"\1", p.get_text(" ", strip=True))
            if text:
                lead = text
                break
    links = soup.select("#mw-normal-catlinks ul li a")
    categories = [a.get_text(strip=True) for a in links]
    return lead, categories
