# Indian Rain Prediction

[![CI](https://github.com/Silence91169/Indian-Rain-prediction/actions/workflows/ci.yml/badge.svg)](https://github.com/Silence91169/Indian-Rain-prediction/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8-F7931E?logo=scikitlearn&logoColor=white)

A Streamlit app that looks up a city's **live temperature and humidity** (Open-Meteo) and returns a rain / no-rain prediction from a logistic-regression classifier.

**Live app:** https://indianrain.streamlit.app/

> **Honest scope.** This is a learning project in building an end-to-end ML app (data → training → artifact → UI → tests → CI). The training labels are **synthetic**: `prepare_data.py` uses real yearly IMD monsoon totals (1901–2016) to decide whether a year was wet, then *simulates* city-level temperature, humidity and a rain label from hand-written rules. The model therefore learns those rules, not real weather. Treat its output as a demo, not a forecast.

## How it works

```mermaid
flowchart LR
    IMD[IMD rainfall 1901-2016] --> Prep[prepare_data.py<br/>seeded synthetic features + labels]
    Prep --> CSV[(city_weather_augmented.csv)]
    CSV --> Train[train_model.py<br/>LogisticRegression, stratified split]
    Train --> Model[(models/model_city.pkl)]
    User[City name] --> API[utils/weather_api.py<br/>Open-Meteo geocode + current weather]
    API --> App[app.py Streamlit]
    Model --> App
    App --> Out[Rain likely / clear + model probability]
```

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit UI; escapes API text before rendering it as HTML |
| `utils/weather_api.py` | Open-Meteo client with timeouts, encoded query params and typed error handling |
| `prepare_data.py` | Builds the seeded synthetic training set |
| `train_model.py` | Trains and saves the classifier; `train()` is importable and tested |
| `tests/` | 11 pytest tests: API client (mocked network) and training/artifact checks |

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q                 # 11 tests, no network needed
streamlit run app.py      # http://localhost:8501
```

Rebuild the data and model:

```bash
python prepare_data.py
python train_model.py
```

## Limitations and next steps

- Labels are simulated, so reported accuracy measures how well the model recovers the simulation rules.
- Next step: replace the synthetic labels with real daily observations (for example Open-Meteo's historical archive API), use a time-based train/test split, and compare against a "same as yesterday" baseline.
- `models/model.pkl` and `threshold.pkl` belong to an earlier seasonal-rainfall version and are not used by the current app.

## License

[MIT](LICENSE)
