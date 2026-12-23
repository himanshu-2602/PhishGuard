"""Test on 20% of the public dataset that the model never saw."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from detector import train, analyze, load_public

tr, te = train_test_split(load_public(), test_size=0.2, stratify=load_public().label, random_state=42)
model = train(pd.concat([pd.read_csv("data.csv"), tr]))
scores = [analyze(model, t)[0] for t in te.text]
for name, cut in (("Phishing only (60+)", 60), ("Suspicious or Phishing (35+)", 35)):
    pred = [int(s >= cut) for s in scores]
    print("\n==", name, "==")
    print(classification_report(te.label, pred, target_names=["safe", "phishing"]))
    print(confusion_matrix(te.label, pred))
