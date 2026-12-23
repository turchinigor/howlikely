from howlikely.classify import load, save, train

TITLES = [
    "Accident grav la Edineț",
    "Accident rutier la Orhei",
    "ДТП в Минске",
    "ДТП под Гродно",
    "Meteo: ploi în weekend",
    "Meteo: soare luni",
    "Курс доллара вырос",
    "Курс евро упал",
]
IS_CRASH = [True, True, True, True, False, False, False, False]
NEW_TITLES = ["Accident grav la Cahul", "ДТП в Бресте", "Meteo: ninsoare", "Курс рубля"]


def test_predicts_obvious_titles() -> None:
    model = train(TITLES, IS_CRASH)
    assert model.predict(NEW_TITLES).tolist() == [True, True, False, False]


def test_saved_model_gives_same_predictions(tmp_path) -> None:
    model = train(TITLES, IS_CRASH)
    path = tmp_path / "model.joblib"
    save(model, path)
    assert load(path).predict(NEW_TITLES).tolist() == model.predict(NEW_TITLES).tolist()
