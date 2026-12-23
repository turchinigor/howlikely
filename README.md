# HowLikely: road safety

Who dies on the world's roads, and why? An exploration of road traffic deaths by country,
sex, and type of road user, using IHME Global Burden of Disease 2023 and WHO road safety data.

The findings go into a blog post with charts, and later into an interactive dashboard.

> All numbers are population-level annual rates. They are not personal predictions.

## Layout

```text
data/
  SOURCES.md     where every data file comes from
  raw/           downloaded files, untouched (not in git)
  processed/     cleaned tables (not in git)
  labels/        hand-made crash labels for 15,000 news stories, without titles
models/          trained crash classifier
notebooks/       analysis
src/howlikely/   reusable code (loading, cleaning, risk calculations)
tests/           tests for src/
```

## Setup

Open the repo in GitHub Codespaces. The dev container installs uv and runs `uv sync`.
Then download the data listed in [data/SOURCES.md](data/SOURCES.md) into `data/raw/`.

```bash
uv run pytest              # run tests
uv run ruff format .       # format code
uv run ruff check .        # lint
uv add <package>           # add a dependency (--dev for tools)
```

In notebooks, pick the `.venv` kernel.

## Crash classifier

`src/howlikely/classify.py` tells from a news title whether the story is about a road crash.
It was trained on 15,000 random 2023 stories from Moldova, Romania and Belarus (Media Cloud),
labelled by hand. See `notebooks/04_crash_classifier.ipynb` for how it was built and tested.

```python
from howlikely import classify

model = classify.load()  # models/crash_classifier.joblib
model.predict(["Accident grav la Cahul", "Курс рубля"])  # array([ True, False])
```

On titles it never saw, it found 90% of crash stories, but about 1 in 3 titles it flagged were
not crashes. Use it for a rough crash share (it runs high), or to pick titles to read, not
for exact counts. It knows Romanian, Russian and Belarusian titles from 2023; other languages,
countries or years may work worse.

The model file is a joblib (pickle) file, which can run code when loaded: load only model files
you trust.

`data/labels/crash_labels_2023.csv` has the labels (`country, id, url, label, where`) without
titles, since titles belong to the news outlets. To retrain, download the titles again from
Media Cloud by story id (see [data/SOURCES.md](data/SOURCES.md)).
