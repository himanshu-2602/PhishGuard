"""PhishGuard: ML + rule based phishing message detector."""
import os
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline, make_union

RULES = [
    (r"https?://|www\.|bit\.ly|tinyurl", "Message mein link hai", 10),
    (r"bit\.ly|tinyurl|https?://\d+\.\d+|\.(xyz|top|tk|click)\b", "Chhupa hua ya suspicious link", 25),
    (r"\b(otp|pin|cvv|password)\b.*\b(share|send|bhej|batao|enter)|\b(share|send|bhejo|batao)\b.*\b(otp|pin|cvv|password)", "OTP/PIN/password maanga ja raha hai", 35),
    (r"urgent|immediately|turant|blocked|suspend|band ho|expire|last chance|aaj hi", "Darane ya jaldi karane wali bhasha", 20),
    (r"won|winner|lottery|prize|reward|cashback|free|jeet|inaam", "Inaam ya free offer ka laalach", 20),
    (r"kyc|verify|update.*(account|pan)|click", "Verify/click karne ko bola hai", 15),
]

def load_public():
    """Mendeley dataset (LABEL, TEXT). smishing = 1, ham and spam = 0."""
    d = pd.read_csv("sms.csv", encoding="latin-1")
    d.columns = d.columns.str.strip().str.lower()
    d = d.dropna(subset=["label", "text"]).drop_duplicates("text")
    d["label"] = (d.label.str.strip().str.lower() == "smishing").astype(int)
    return d[["text", "label"]]

def train(df=None):
    if df is None:
        df = pd.read_csv("data.csv")
        if os.path.exists("sms.csv"):
            df = pd.concat([df, load_public()])
    features = make_union(
        TfidfVectorizer(ngram_range=(1, 2)),
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    )
    model = make_pipeline(features, LogisticRegression(C=10, max_iter=1000, class_weight="balanced"))
    model.fit(df.text, df.label)
    return model

def analyze(model, text):
    ml = model.predict_proba([text])[0][1] * 100
    low = text.lower()
    safe_warning = re.search(r"(do not|never|don't) share|share na kare", low)
    hits = [(why, pts) for pat, why, pts in RULES
            if re.search(pat, low) and not (safe_warning and "OTP" in why)]
    rule = min(sum(p for _, p in hits), 100)
    score = round(0.6 * ml + 0.4 * rule)
    if rule >= 60:
        score = max(score, 70)
    verdict = "Phishing" if score >= 60 else "Suspicious" if score >= 35 else "Safe lagta hai"
    return score, verdict, [why for why, _ in hits]
