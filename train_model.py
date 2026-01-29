import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 1. Load the Augmented Dataset
file_path = "data/city_weather_augmented.csv"
try:
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print(f"Error: File {file_path} not found. Please run prepare_data.py first.")
    exit()

# 2. Explore
print(f"Dataset Shape: {df.shape}")
print(df.head())

# 3. Define Features & Target
# Features: Temperature, Humidity
# Target: Rain (1/0)
features = ['Temperature', 'Humidity']
X = df[features]
y = df['Rain']

# 4. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train Model
model = LogisticRegression()
model.fit(X_train, y_train)

# 6. Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 7. Save Model
joblib.dump(model, 'models/model_city.pkl')
print("Model saved as 'models/model_city.pkl'")
