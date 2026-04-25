import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.naive_bayes import MultinomialNB



df = pd.read_csv("tickets_train.csv")



df["priority_label"] = np.where(
    df["priority"] >= 2.1,
    "alta",
    np.where(df["priority"] >= 1.6, "media", "bassa")
)

df["label"] = np.where(
    df["label"] == "t",
    "tecnico",
    np.where(df["label"] == "am", "amministrativo", "commerciale")
)

X_cat = df["text"]
y_cat = df["label"]

X_pri = df["text"]
y_pri = df["priority_label"]

# SPLIT
Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    X_cat, y_cat, test_size=0.2, random_state=42
)

Xp_train, Xp_test, yp_train, yp_test = train_test_split(
    X_pri, y_pri, test_size=0.2, random_state=42
)

# MODELLI Logistic Regression
model_cat_lr = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

model_pri_lr = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

# MODELLI Naive Bayes
model_nb_cat = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", MultinomialNB())
])

model_nb_pri = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", MultinomialNB())
])

# TRAINING
model_cat_lr.fit(Xc_train, yc_train)
model_pri_lr.fit(Xp_train, yp_train)

model_nb_cat.fit(Xc_train, yc_train)
model_nb_pri.fit(Xp_train, yp_train)

# FUNZIONI PER PREDIRE singole frasi da importare nelal GUI
def predict_category_lr(text):
    return model_cat_lr.predict([text])[0]

def predict_priority_lr(text):
    return model_pri_lr.predict([text])[0]

def predict_category_nb(text):
    return model_nb_cat.predict([text])[0]

def predict_priority_nb(text):
    return model_nb_pri.predict([text])[0]
