# Indian Rain Prediction System

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Compute-013243?logo=numpy&logoColor=white)
![Joblib](https://img.shields.io/badge/Joblib-Serialization-3B82F6)

## Overview
Indian Rain Prediction System is a Streamlit-based ML app that forecasts monsoon rainfall outcomes using historical Indian rainfall data. It provides a simple UI for entering early monsoon month rainfall (June–August), visualizes the inputs, and predicts whether seasonal rainfall is likely to be high based on a trained scikit-learn model and threshold.

## Live Services
| Layer  | Platform | Link |
|--------|----------|------|
| Web App | Streamlit Community Cloud | https://indianrain.streamlit.app/ |
| Code | GitHub | https://github.com/Silence91169/Indian-Rain-prediction |

## Repository Structure
```
.
├─ app.py                          # Streamlit UI for rainfall prediction
├─ train_model.py                  # Model training script
├─ prepare_data.py                 # Data preparation pipeline
├─ requirements.txt                # Python dependencies
├─ data/
│  ├─ India_rainfall_act_dep_1901_2016_1.csv
│  └─ city_weather_augmented.csv
├─ models/
│  ├─ model.pkl                    # Trained model artifact
│  ├─ model_city.pkl               # Secondary model artifact
│  └─ threshold.pkl                # Decision threshold
└─ utils/
   └─ weather_api.py               # Weather API helper
```

## Tech Stack
- **Language:** Python  
- **App Framework:** Streamlit  
- **ML/DS:** scikit-learn, pandas, NumPy  
- **Serialization:** joblib  

## High-Level Architecture
- **Streamlit UI (`app.py`)** collects June–August rainfall values and renders charts and prediction output.
- **Model Layer (`models/*.pkl`)** provides serialized ML models and threshold data loaded at runtime.
- **Training Pipeline (`train_model.py`, `prepare_data.py`)** processes historical datasets from `data/` and builds the model artifacts.
- **Utilities (`utils/weather_api.py`)** provides a helper module for weather data integration if needed.

## Features
- Streamlit web UI for entering monthly rainfall
- Dynamic bar chart of inputs
- ML prediction based on trained model artifacts
- Threshold-based output for high/normal rainfall
- Reproducible training pipeline and prepared datasets
- Local model artifact loading via joblib

## API Endpoints
No backend API endpoints are defined. The app runs as a Streamlit UI.

## Installation

### Prerequisites
- Python 3.10+ (recommended)
- pip

### Steps
```bash
# Create and activate a virtual environment (macOS)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
python -m pip install -r requirements.txt
```

## Environment Variables
No required environment variables are referenced by the core app or training scripts.

## Usage

### Run the app
```bash
streamlit run app.py
```
Open: `http://localhost:8501`

### Train the model (optional)
```bash
python train_model.py
```

### Prepare data (optional)
```bash
python prepare_data.py
```

## Roadmap
No explicit TODOs or planned features are documented in the repository.

## Authors
- **Silence91169** (GitHub)
