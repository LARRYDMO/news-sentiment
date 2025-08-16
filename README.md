# Indian News Sentiment (End-to-End)

## Structure
- `ml_training.ipynb` — Train TF‑IDF + Logistic Regression on **your dataset** at `data/news.csv` (`text`, `label`).
- `models/` — Saved `vectorizer.pkl`, `sentiment_model.pkl` after training.
- `scripts/`
  - `scrape_ndtv.py` — Scrapes NDTV latest headlines.
  - `predict_live.py` — Loads model and predicts sentiment for scraped headlines.
- `backend/` — FastAPI app (`app.py`) serving `/health` and `/predict` with CORS.
- `frontend/` — `index.html` to interact with the API.

## Quickstart
1) **Put dataset** at `data/news.csv` with columns `text`, `label`.
2) **Train** (run `ml_training.ipynb`) → creates `models/vectorizer.pkl` and `models/sentiment_model.pkl`.
3) **Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   python app.py   # http://127.0.0.1:8000/health
   ```
4) **Frontend**: open `frontend/index.html` in a browser, set backend URL, and test a text.
5) **Live scrape + batch predict**
   ```bash
   python scripts/scrape_ndtv.py
   python scripts/predict_live.py
   ```

> Notes
- The NDTV client-side fetch may be blocked by CORS; use `scripts/scrape_ndtv.py` for server-side scraping instead.
- If your labels are not {positive,negative,neutral}, the API still returns the string class names you trained on.
