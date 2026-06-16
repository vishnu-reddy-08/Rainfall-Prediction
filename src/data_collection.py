"""
data_collection.py
------------------
Handles dataset generation (synthetic) and loading for the Rainfall Prediction project.
Source style: Bureau of Meteorology / NOAA weather data.
"""

import pandas as pd
import numpy as np
import os

RANDOM_SEED = 42

LOCATIONS = [
    "Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide",
    "Canberra", "Darwin", "Hobart", "New York", "London",
    "Tokyo", "Mumbai", "Cape Town", "Toronto", "Berlin"
]

WIND_DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def generate_dataset(n_samples: int = 5000, save_path: str = "data/rainfall.csv") -> pd.DataFrame:
    """
    Generate a synthetic rainfall dataset mimicking real-world meteorological data.
    Features mirror those found in Bureau of Meteorology / NOAA datasets.
    """
    np.random.seed(RANDOM_SEED)

    dates = pd.date_range(start="2018-01-01", periods=n_samples, freq="D")

    # --- Core weather features ---
    min_temp   = np.random.normal(loc=12, scale=6, size=n_samples).round(1)
    max_temp   = min_temp + np.random.uniform(5, 15, n_samples).round(1)
    temp_3pm   = (min_temp + max_temp) / 2 + np.random.normal(0, 2, n_samples)
    humidity   = np.clip(np.random.normal(65, 18, n_samples), 10, 100).round(1)
    pressure   = np.random.normal(1015, 8, n_samples).round(1)
    wind_speed = np.abs(np.random.normal(25, 12, n_samples)).round(1)
    wind_dir   = np.random.choice(WIND_DIRS, size=n_samples)
    cloud      = np.random.randint(0, 9, n_samples)
    rainfall   = np.where(
        np.random.rand(n_samples) < 0.35,
        np.random.exponential(scale=5, size=n_samples).round(1),
        0.0
    )
    evaporation = np.abs(np.random.normal(5, 2, n_samples)).round(1)
    sunshine    = np.clip(np.random.normal(7, 3, n_samples), 0, 14).round(1)
    location    = np.random.choice(LOCATIONS, size=n_samples)

    # --- Target: RainToday ---
    rain_today = (rainfall > 1.0).astype(int)

    # --- Target: RainTomorrow (correlated with humidity, cloud, RainToday) ---
    rain_prob = (
        2.0  * rain_today
        + 0.06 * (humidity - 50)
        + 0.40 * (cloud - 4)
        - 0.04 * (pressure - 1015)
        - 0.03 * (max_temp - 20)
        + np.random.normal(0, 0.5, n_samples)
    )
    rain_prob = 1 / (1 + np.exp(-rain_prob))          # sigmoid
    rain_tomorrow = (rain_prob > np.random.rand(n_samples)).astype(int)

    # --- Introduce ~5% missing values (realistic scenario) ---
    df = pd.DataFrame({
        "Date":         dates.strftime("%Y-%m-%d"),
        "Location":     location,
        "MinTemp":      min_temp,
        "MaxTemp":      max_temp,
        "Rainfall":     rainfall,
        "Evaporation":  evaporation,
        "Sunshine":     sunshine,
        "WindDir":      wind_dir,
        "WindSpeed":    wind_speed,
        "Humidity":     humidity,
        "Pressure":     pressure,
        "Cloud":        cloud,
        "Temp":         temp_3pm.round(1),
        "RainToday":    rain_today,
        "RainTomorrow": rain_tomorrow,
    })

    for col in ["MinTemp", "MaxTemp", "Rainfall", "Humidity", "Pressure", "WindSpeed",
                "Evaporation", "Sunshine", "Temp"]:
        mask = np.random.rand(n_samples) < 0.05
        df.loc[mask, col] = np.nan

    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    df.to_csv(save_path, index=False)
    print(f"[DataCollection] Dataset generated: {len(df)} rows  →  {save_path}")
    return df


def load_dataset(path: str = "data/rainfall.csv") -> pd.DataFrame:
    """Load dataset from CSV; generate if it doesn't exist."""
    if not os.path.exists(path):
        print("[DataCollection] No dataset found — generating synthetic data …")
        return generate_dataset(save_path=path)
    df = pd.read_csv(path)
    print(f"[DataCollection] Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


if __name__ == "__main__":
    df = generate_dataset()
    print(df.head())
