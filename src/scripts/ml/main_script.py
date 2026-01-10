import joblib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

CSV_FILE_PATH = "tasks_learn.csv"

def learn():
    data = pd.read_csv(CSV_FILE_PATH)

    x = data["task_description"]
    y = data["priority"]

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    model = make_pipeline(CountVectorizer(), MultinomialNB())

    model.fit(x_train, y_train)

    joblib.dump(model, "task_priority_model.joblib")

if True:
    learn()
