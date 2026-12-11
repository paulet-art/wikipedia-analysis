# What Africa reads on Wikipedia (Group 3)

We study the page views of 8 African-language Wikipedias (sw, rw, ha, yo, am, so, zu, ig; desktop and mobile):
what each edition reads, what trends, when it is read, and a small trending-topics explorer.
A plain-language walkthrough of every file is in `project_guide.pdf` (source `project_guide.tex`).

## Setup
```
pip install -r requirements.txt      # Java 17+ is needed by Spark
```
Edit `USER_AGENT` in `src/config.py` (group name + a real contact email). Run everything from this folder.

## Run (in this order)
1. `python src/download.py` - 20 hourly files, see `data/README.md`
2. `python src/spark.py` - Stage 2: clean, Parquet, trending score, top 20, hour shares (timings in `reports/timings.csv`)
3. `python src/scrape.py` - Stage 3: fetch ~200 articles (`MAX_PAGES=20` for a quick test)
4. `python src/parse.py` - lead, categories, language links, topic
5. `notebooks/analysis.ipynb` - Stage 4: three questions, independent check
6. `notebooks/explorer.ipynb` - Stage 5: `trending(edition, date, k)` and `related(title, edition)`

## Time
All reported times use Rwandan time (CAT, UTC+2): hour-of-day shares and collection timestamps. Wikimedia file names are in UTC (00, 06, 12, 18 UTC = 02, 08, 14, 20 in Rwanda), so we convert them in `spark.py`. The sampled hours never cross midnight, so dates are the same in both.

## Data choices (honest limits)
- 19 files (5 days x 4 hours every 6 h; the last one, 2026-11-29 18:00, could not be downloaded: dumps.wikimedia.org stopped answering) instead of the 168 hourly files, because no shared data was available. Hour-of-day shares have 6-hour resolution; trending scores exist for the last 2 days only.
- Because only 4 hours per day are sampled, `MIN_VIEWS` is 5 and `MAX_HOUR_SHARE` is 0.6 (`src/config.py`).
- Hourly files only list pages with views, so hours with 0 views are missing from `related()` series.
- Small editions (yo, zu, ig) have almost no trending rows, and ~110 articles were scraped instead of ~200. No subject trended in more than one edition in this sample.
- Topic labels are keyword based.

## Main findings
Details and charts are in `notebooks/analysis.ipynb`.
- **Topics:** most views go to articles outside our topic keywords; people is the largest named topic in every edition except Amharic, where sport leads.
- **Several editions at once:** almost every subject was read in one edition only; none in three or more.
- **Time of day:** all eight editions are lowest at about 02:00 and highest at about 14:00 (Rwanda time).
- **Also:** Swahili is 41% of views; Yoruba, Igbo and Zulu are read mostly on desktop.

## Course code
`src/bda.py` contains `spark()` from the instructor's course `bda.py` (plus our small `log_time` and `folder_size_mb` helpers).

## AI assistants
Claude Code was used for debugging, code drafting and explanations; the team reviewed and can explain the code.

## Sources
Page views: Wikimedia Foundation (dumps.wikimedia.org). Article text: Wikipedia, CC BY-SA.
