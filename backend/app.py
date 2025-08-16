
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import pickle
import numpy as np
from tensorflow.keras.models import load_model

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")
TOKENIZER_PATH = os.path.join(MODELS_DIR, "tokenizer.pkl")
MODEL_PATH = os.path.join(MODELS_DIR, "sentiment_lstm_model.h5")

# Load tokenizer and LSTM model
with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)
model = load_model(MODEL_PATH)

# You may want to keep these consistent with your training
max_len = 100

app = FastAPI(title="Indian News Sentiment API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(payload: TextIn):
    seq = tokenizer.texts_to_sequences([payload.text])
    padded = np.array(np.pad(seq, ((0,0),(max_len-len(seq[0]),0)), 'constant')) if len(seq[0]) < max_len else np.array(seq)
    padded = padded[:,:max_len] if padded.shape[1] > max_len else padded
    pred = model.predict(padded)
    label_idx = int(np.argmax(pred, axis=1)[0])
    # You need to provide the label_map used during training
    label_map = {0: "negative", 1: "neutral", 2: "positive"}  # Update as needed
    label = label_map.get(label_idx, str(label_idx))
    probability = float(np.max(pred))
    return {"label": label, "probability": probability}
