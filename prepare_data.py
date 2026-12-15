import pandas as pd
import numpy as np

def prepare_augmented_data(seed=42):
    # Fixed seed so the synthetic dataset (and therefore the model) is reproducible.
    np.random.seed(seed)
    print("Loading original dataset...")
    try:
        # Load original data
        df_orig = pd.read_csv("data/India_rainfall_act_dep_1901_2016_1.csv")
    except FileNotFoundError:
        print("Error: Original data file not found.")
        return

    print("Augmenting data with synthetic City, Temperature, and Humidity features...")
    
    # List of major Indian cities for simulation
    cities = [
        "Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", 
        "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Chandigarh"
    ]
    
    augmented_data = []

    # Iterate through original years and create synthetic entries for cities
    for _, row in df_orig.iterrows():
        year = row['YEAR']
        avg_rain_jun_sept = row['Actual Rainfall: JUN-SEPT']
        
        for city in cities:
            # Synthetic Logic:
            # 1. Temperature: Random value between 20°C and 40°C
            # 2. Humidity: Correlated with rain (Higher rain -> Higher humidity)
            # 3. Rain Target: If Year was Rainy -> High chance of rain this day in simulation
            
            temp = np.random.uniform(20.0, 40.0)
            
            # Base humidity
            humidity = np.random.uniform(30.0, 80.0)
            
            # Adjust features based on if it was a high rainfall year
            is_rainy_year = avg_rain_jun_sept > 800  # Threshold from prev analysis
            
            if is_rainy_year:
                humidity += np.random.uniform(10, 20) # Higher humidity in rainy years
                temp -= np.random.uniform(2, 5)       # Slightly cooler in rain
            
            # Cap values
            humidity = min(humidity, 100.0)
            
            # Define Target 'Rain' (1=Yes, 0=No)
            # Logic: High Humidity (>70) + Moderate Temp (<35) -> Likely Rain
            rain_prob = 0.1
            if humidity > 70: rain_prob += 0.4
            if temp < 32: rain_prob += 0.2
            if is_rainy_year: rain_prob += 0.1
            
            rain = 1 if np.random.random() < rain_prob else 0
            
            augmented_data.append({
                'Year': year,
                'City': city,
                'Temperature': round(temp, 1),
                'Humidity': round(humidity, 1),
                'Rain': rain
            })

    df_new = pd.DataFrame(augmented_data)
    
    output_path = "data/city_weather_augmented.csv"
    df_new.to_csv(output_path, index=False)
    print(f"Augmented dataset saved to {output_path}")
    print(f"Shape: {df_new.shape}")
    print(df_new.head())

if __name__ == "__main__":
    prepare_augmented_data()
