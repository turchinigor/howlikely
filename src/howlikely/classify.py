"""Crash classifier: is a news title about a road crash?

Trained on the labelled Media Cloud titles from notebook 03. Works on Romanian,
Russian and Belarusian titles; see notebook 04 for how well.
"""

from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline

MODEL_PATH = Path(__file__).parents[2] / "models/crash_classifier.joblib"


def make_model() -> Pipeline:
    """Untrained model: 3-5 letter pieces of each word, then logistic regression."""
    return make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2),
        LogisticRegression(class_weight="balanced", max_iter=1000),
    )


def train(titles: list[str], is_crash: list[bool]) -> Pipeline:
    return make_model().fit(titles, is_crash)


def save(model: Pipeline, path: Path = MODEL_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)


def load(path: Path = MODEL_PATH) -> Pipeline:
    # joblib runs code while loading: only load model files you trust
    return joblib.load(path)
