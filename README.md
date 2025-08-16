# Indian News Sentiment Analysis

A full-stack application to analyze sentiment of Indian news headlines using an LSTM model. The project includes:
- Python backend (FastAPI) for sentiment prediction
- Jupyter notebook for model training
- Frontend (HTML/CSS/JS) for user interaction and live news sentiment display

## Features

- Analyze sentiment of any news headline or snippet
- Fetch latest headlines from Times of India and Economic Times, with sentiment
- Headlines are clickable and link to the original news articles
- Uses a trained LSTM model (TensorFlow/Keras)

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/LARRYDMO/news-sentiment.git
cd news-sentiment/indian-news-sentiment
```

### 2. Python Environment

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

### 3. Train the Model (Optional)

Open `ml_training.ipynb` in Jupyter and run all cells to train and save the LSTM model and tokenizer.

### 4. Run the Backend

```bash
cd backend
uvicorn app:app --reload
```
Backend runs at `http://127.0.0.1:8000`

### 5. Run the Frontend

```bash
cd ../frontend
python -m http.server 8080
```
Frontend runs at `http://localhost:8080`

## Usage

- Open the frontend in your browser.
- Analyze a single headline or fetch latest news and view their sentiment.
- Click on any headline to visit the original news article.

## File Structure

```
indian-news-sentiment/
    backend/
        app.py
        requirements.txt
        fetch_and_predict.py
    frontend/
        index.html
    ml_training.ipynb
    README.md
    models/
    data/
```

## Notes

- Make sure the backend is running before using the frontend.
- The frontend uses [rss2json](https://rss2json.com/) API to fetch RSS feeds as JSON.
- The backend uses TensorFlow/Keras for LSTM model inference.

## License

MIT

---

Feel free to modify this README for your specific needs!
