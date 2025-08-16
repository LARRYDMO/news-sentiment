import joblib, pandas as pd
from scripts.scrape_ndtv import fetch_ndtv_latest

VEC_PATH = "models/vectorizer.pkl"
MODEL_PATH = "models/sentiment_model.pkl"

vectorizer = joblib.load(VEC_PATH)
model = joblib.load(MODEL_PATH)

heads = fetch_ndtv_latest()
X = vectorizer.transform(heads)
preds = model.predict(X)

df = pd.DataFrame({"headline": heads, "prediction": preds})
print(df.head(20).to_string(index=False))
df.to_csv("live_predictions.csv", index=False)
print("Saved live_predictions.csv")
