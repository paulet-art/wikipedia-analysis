import gzip
import io
import json
import re
import time
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser
 
import requests
from bs4 import BeautifulSoup

# 3. The lead and categories of a Wikipedia article
 
def lead_and_categories(html):
    """Return (first paragraph, list of categories) of a Wikipedia article page."""
    soup = BeautifulSoup(html, "html.parser")
    body = soup.select_one("div.mw-parser-output")
    lead = ""
    if body is not None:
        for p in body.find_all("p"):
            if p.find_parent("table"):          # skip text inside the infobox
                continue
            text = re.sub(r"\s+([.,;:)])", r"\1", p.get_text(" ", strip=True))
            if text:
                lead = text
                break
    links = soup.select("#mw-normal-catlinks ul li a")
    categories = [a.get_text(strip=True) for a in links]
    return lead, categories
 