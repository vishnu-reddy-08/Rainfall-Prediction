"""
app.py — Updated to serve the frontend website + REST API
"""

import json
import os
import sys

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.predict import predict_single

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def load_env():
    env_path = os.path.join(BASE_DIR, ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if "=" in line and not line.startswith("#"):
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip().strip('"').strip("'")

load_env()
OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY")

app = FastAPI(
    title="Rainfall Prediction API",
    description="ML-powered REST API — Random Forest + GridSearchCV",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Serve frontend static files ───────────────────────────────────────────────
frontend_dir = os.path.join(BASE_DIR, "frontend")
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

# ── Serve EDA + model output images ──────────────────────────────────────────
outputs_dir = os.path.join(BASE_DIR, "outputs")
app.mount("/outputs", StaticFiles(directory=outputs_dir), name="outputs")


# ── Indian Cities Registry ────────────────────────────────────────────────────
INDIAN_CITIES = {
    "Mumbai":           {"lat": 19.0760, "lon": 72.8777, "state": "Maharashtra"},
    "Delhi":            {"lat": 28.6139, "lon": 77.2090, "state": "Delhi"},
    "Bangalore":        {"lat": 12.9716, "lon": 77.5946, "state": "Karnataka"},
    "Chennai":          {"lat": 13.0827, "lon": 80.2707, "state": "Tamil Nadu"},
    "Kolkata":          {"lat": 22.5726, "lon": 88.3639, "state": "West Bengal"},
    "Hyderabad":        {"lat": 17.3850, "lon": 78.4867, "state": "Telangana"},
    "Pune":             {"lat": 18.5204, "lon": 73.8567, "state": "Maharashtra"},
    "Ahmedabad":        {"lat": 23.0225, "lon": 72.5714, "state": "Gujarat"},
    "Jaipur":           {"lat": 26.9124, "lon": 75.7873, "state": "Rajasthan"},
    "Lucknow":          {"lat": 26.8467, "lon": 80.9462, "state": "Uttar Pradesh"},
    "Surat":            {"lat": 21.1702, "lon": 72.8311, "state": "Gujarat"},
    "Nagpur":           {"lat": 21.1458, "lon": 79.0882, "state": "Maharashtra"},
    "Indore":           {"lat": 22.7196, "lon": 75.8577, "state": "Madhya Pradesh"},
    "Bhopal":           {"lat": 23.2599, "lon": 77.4126, "state": "Madhya Pradesh"},
    "Visakhapatnam":    {"lat": 17.6868, "lon": 83.2185, "state": "Andhra Pradesh"},
    "Patna":            {"lat": 25.5941, "lon": 85.1376, "state": "Bihar"},
    "Vadodara":         {"lat": 22.3072, "lon": 73.1812, "state": "Gujarat"},
    "Goa":              {"lat": 15.4989, "lon": 73.8278, "state": "Goa"},
    "Kochi":            {"lat": 9.9312,  "lon": 76.2673, "state": "Kerala"},
    "Thiruvananthapuram": {"lat": 8.5241, "lon": 76.9366, "state": "Kerala"},
    "Coimbatore":       {"lat": 11.0168, "lon": 76.9558, "state": "Tamil Nadu"},
    "Mysore":           {"lat": 12.2958, "lon": 76.6394, "state": "Karnataka"},
    "Chandigarh":       {"lat": 30.7333, "lon": 76.7794, "state": "Chandigarh"},
    "Bhubaneswar":      {"lat": 20.2961, "lon": 85.8245, "state": "Odisha"},
    "Guwahati":         {"lat": 26.1445, "lon": 91.7362, "state": "Assam"},
    "Dehradun":         {"lat": 30.3165, "lon": 78.0322, "state": "Uttarakhand"},
    "Amritsar":         {"lat": 31.6340, "lon": 74.8723, "state": "Punjab"},
    "Ranchi":           {"lat": 23.3441, "lon": 85.3096, "state": "Jharkhand"},
    "Adilabad":         {"lat": 19.6759, "lon": 78.5340, "state": "Telangana"},
    "Bhadradri Kothagudem": {"lat": 17.5255, "lon": 80.6125, "state": "Telangana"},
    "Hanumakonda":      {"lat": 18.0143, "lon": 79.5636, "state": "Telangana"},
    "Jagtial":          {"lat": 18.7983, "lon": 78.9136, "state": "Telangana"},
    "Jangaon":          {"lat": 17.7214, "lon": 79.1627, "state": "Telangana"},
    "Jayashankar Bhupalpally": {"lat": 18.4312, "lon": 79.8647, "state": "Telangana"},
    "Jogulamba Gadwal": {"lat": 16.2750, "lon": 77.8016, "state": "Telangana"},
    "Kamareddy":        {"lat": 18.3183, "lon": 78.3370, "state": "Telangana"},
    "Karimnagar":       {"lat": 18.4386, "lon": 79.1288, "state": "Telangana"},
    "Khammam":          {"lat": 17.2473, "lon": 80.1514, "state": "Telangana"},
    "Komaram Bheem Asifabad": {"lat": 19.3621, "lon": 79.2891, "state": "Telangana"},
    "Mahabubabad":      {"lat": 17.5956, "lon": 80.0125, "state": "Telangana"},
    "Mahabubnagar":     {"lat": 16.7383, "lon": 77.9942, "state": "Telangana"},
    "Mancherial":       {"lat": 18.8679, "lon": 79.4439, "state": "Telangana"},
    "Medak":            {"lat": 18.0460, "lon": 78.2638, "state": "Telangana"},
    "Medchal-Malkajgiri": {"lat": 17.5670, "lon": 78.5134, "state": "Telangana"},
    "Mulugu":           {"lat": 18.1925, "lon": 79.9431, "state": "Telangana"},
    "Nagarkurnool":     {"lat": 16.4858, "lon": 78.5701, "state": "Telangana"},
    "Nalgonda":         {"lat": 17.0575, "lon": 79.2684, "state": "Telangana"},
    "Narayanpet":       {"lat": 16.7378, "lon": 77.4975, "state": "Telangana"},
    "Nirmal":           {"lat": 19.0964, "lon": 78.3429, "state": "Telangana"},
    "Nizamabad":        {"lat": 18.6725, "lon": 78.0941, "state": "Telangana"},
    "Peddapalli":       {"lat": 18.6186, "lon": 79.3824, "state": "Telangana"},
    "Rajanna Sircilla": {"lat": 18.3900, "lon": 78.8353, "state": "Telangana"},
    "Ranga Reddy":      {"lat": 17.1979, "lon": 78.2917, "state": "Telangana"},
    "Sangareddy":       {"lat": 17.6139, "lon": 78.0800, "state": "Telangana"},
    "Siddipet":         {"lat": 18.1018, "lon": 78.8520, "state": "Telangana"},
    "Suryapet":         {"lat": 17.1350, "lon": 79.6236, "state": "Telangana"},
    "Vikarabad":        {"lat": 17.3364, "lon": 77.9048, "state": "Telangana"},
    "Wanaparthy":       {"lat": 16.3625, "lon": 78.0625, "state": "Telangana"},
    "Warangal":         {"lat": 17.9689, "lon": 79.5941, "state": "Telangana"},
    "Yadadri Bhuvanagiri": {"lat": 17.5111, "lon": 78.8953, "state": "Telangana"},
}

# WMO Weather Code → (emoji, description, type)
WMO_CODES = {
    0:  ("🌞", "Clear Sky",          "clear"),
    1:  ("🌤️", "Mainly Clear",       "clear"),
    2:  ("⛅",  "Partly Cloudy",      "cloudy"),
    3:  ("☁️",  "Overcast",           "cloudy"),
    45: ("🌫️", "Foggy",              "cloudy"),
    48: ("🌫️", "Rime Fog",           "cloudy"),
    51: ("🌦️", "Light Drizzle",      "rainy"),
    53: ("🌦️", "Drizzle",            "rainy"),
    55: ("🌦️", "Heavy Drizzle",      "rainy"),
    61: ("🌧️", "Light Rain",         "rainy"),
    63: ("🌧️", "Rain",               "rainy"),
    65: ("🌧️", "Heavy Rain",         "rainy"),
    71: ("🌨️", "Light Snow",         "cloudy"),
    73: ("❄️",  "Snow",               "cloudy"),
    80: ("🌦️", "Rain Showers",       "rainy"),
    81: ("🌧️", "Showers",            "rainy"),
    82: ("⛈️",  "Heavy Showers",      "rainy"),
    95: ("⛈️",  "Thunderstorm",       "stormy"),
    96: ("⛈️",  "Thunderstorm",       "stormy"),
    99: ("⛈️",  "Heavy Thunderstorm", "stormy"),
}

def degrees_to_compass(deg: float) -> str:
    dirs = ["N","NNE","NE","ENE","E","ESE","SE","SSE",
            "S","SSW","SW","WSW","W","WNW","NW","NNW"]
    return dirs[round(deg / 22.5) % 16]

def cloud_pct_to_okta(pct: float) -> int:
    """Convert cloud cover % (0-100) to oktas (0-8)."""
    return round(pct / 100 * 8)


# ── Request / Response Models ─────────────────────────────────────────────────
class WeatherInput(BaseModel):
    Location:    str   = Field("Mumbai")
    MinTemp:     float = Field(12.0)
    MaxTemp:     float = Field(22.0)
    Rainfall:    float = Field(0.0)
    Evaporation: float = Field(5.0)
    Sunshine:    float = Field(7.0)
    WindDir:     str   = Field("SW")
    WindSpeed:   float = Field(25.0)
    Humidity:    float = Field(65.0)
    Pressure:    float = Field(1015.0)
    Cloud:       int   = Field(4)
    Temp:        float = Field(18.0)
    RainToday:   int   = Field(0)
    threshold:   float = Field(0.50)


class PredictionResponse(BaseModel):
    location:        str
    rain_tomorrow:   str
    prediction:      int
    probability:     float
    probability_pct: str
    threshold_used:  float


class LiveWeatherResponse(BaseModel):
    city:         str
    state:        str
    temp:         float
    feels_like:   float
    min_temp:     float
    max_temp:     float
    humidity:     int
    wind_speed:   float
    wind_dir:     str
    wind_deg:     float
    pressure:     float
    cloud_pct:    int
    cloud_okta:   int
    rainfall_mm:  float
    sunshine_hrs: float
    evaporation:  float
    rain_today:   int
    weather_icon: str
    weather_desc: str
    weather_type: str


# ── Routes ────────────────────────────────────────────────────────────────────
@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(os.path.join(frontend_dir, "index.html"))


@app.get("/api/health", tags=["Health"])
def health():
    return {"status": "ok", "message": "Rainfall Prediction API is running"}


@app.get("/api/cities", tags=["Weather"])
def list_cities():
    """List all supported Indian cities."""
    return [
        {"city": city, "state": info["state"], "lat": info["lat"], "lon": info["lon"]}
        for city, info in INDIAN_CITIES.items()
    ]


@app.get("/api/weather/{city}", response_model=LiveWeatherResponse, tags=["Weather"])
def get_live_weather(city: str):
    """Fetch live current weather from OpenWeather for any city."""
    import urllib.request
    import urllib.parse

    if not OPENWEATHER_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="OpenWeather API key not configured. Please check your .env file."
        )

    safe_city = urllib.parse.quote(city)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={safe_city}&appid={OPENWEATHER_API_KEY}&units=metric"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "RainCast-AI-App"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise HTTPException(status_code=404, detail=f"City '{city}' not found on OpenWeather.")
        raise HTTPException(status_code=502, detail=f"OpenWeather API error: HTTP {e.code}")
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch weather: {str(e)}")

    # Extract weather info
    main_data = data.get("main", {})
    wind_data = data.get("wind", {})
    clouds_data = data.get("clouds", {})
    rain_data = data.get("rain", {})
    sys_data = data.get("sys", {})

    temp = round(main_data.get("temp", 25.0), 1)
    feels_like = round(main_data.get("feels_like", 25.0), 1)
    min_temp = round(main_data.get("temp_min", temp - 3.0), 1)
    max_temp = round(main_data.get("temp_max", temp + 3.0), 1)
    humidity = int(main_data.get("humidity", 60))
    pressure = round(main_data.get("pressure", 1013.0), 1)
    
    wind_speed_ms = wind_data.get("speed", 5.0)
    wind_speed_kmh = round(wind_speed_ms * 3.6, 1)
    wind_deg = float(wind_data.get("deg", 180.0))
    wind_dir = degrees_to_compass(wind_deg)

    cloud_pct = int(clouds_data.get("all", 50))
    cloud_okta = cloud_pct_to_okta(cloud_pct)

    # Precipitation: OpenWeather provides "1h" or "3h" in the "rain" dict
    rain_1h = rain_data.get("1h", 0.0)
    rain_3h = rain_data.get("3h", 0.0)
    # Estimate total rainfall based on what is available
    rainfall_mm = round(rain_1h if rain_1h > 0 else (rain_3h / 3.0 if rain_3h > 0 else 0.0), 1)

    # Estimate sunshine duration (in seconds/hours) based on cloud cover
    # 0% cloud -> ~10 hours, 100% cloud -> ~1 hour
    sunshine_hrs = round(max(1.0, 10.0 - (cloud_pct / 100.0 * 9.0)), 1)

    # Estimate evapotranspiration (in mm) based on temperature and cloud cover/humidity
    # Standard pan evaporation estimation: max(0.5, (Temp * 0.15) - (humidity * 0.02))
    evaporation = round(max(0.5, (temp * 0.15) - (humidity * 0.02)), 1)

    # Parse weather conditions
    weather_list = data.get("weather", [])
    if weather_list:
        cond = weather_list[0]
        weather_id = cond.get("id", 800)
        weather_desc = cond.get("description", "Unknown").title()
        ow_icon = cond.get("icon", "01d")
        
        # Determine type
        if weather_id < 300: # 2xx Thunderstorm
            weather_type = "stormy"
            weather_icon = "⛈️"
        elif weather_id < 600: # 3xx Drizzle / 5xx Rain
            weather_type = "rainy"
            weather_icon = "🌧️"
        elif weather_id < 700: # 6xx Snow
            weather_type = "cloudy"
            weather_icon = "🌨️"
        elif weather_id < 800: # 7xx Atmosphere (Fog/Mist)
            weather_type = "cloudy"
            weather_icon = "🌫️"
        elif weather_id == 800: # 800 Clear
            weather_type = "clear"
            weather_icon = "🌞" if "d" in ow_icon else "🌙"
        else: # 80x Clouds
            weather_type = "cloudy"
            # Customize cloud sub-icons
            weather_icon = "🌤️" if weather_id == 801 else "⛅" if weather_id == 802 else "☁️"
    else:
        weather_type = "clear"
        weather_icon = "🌞"
        weather_desc = "Clear Sky"

    # Try to find matching state or default to country code
    city_info = INDIAN_CITIES.get(city)
    state = city_info["state"] if city_info else sys_data.get("country", "Global")

    return LiveWeatherResponse(
        city         = data.get("name", city),
        state        = state,
        temp         = temp,
        feels_like   = feels_like,
        min_temp     = min_temp,
        max_temp     = max_temp,
        humidity     = humidity,
        wind_speed   = wind_speed_kmh,
        wind_dir     = wind_dir,
        wind_deg     = wind_deg,
        pressure     = pressure,
        cloud_pct    = cloud_pct,
        cloud_okta   = cloud_okta,
        rainfall_mm  = rainfall_mm,
        sunshine_hrs = sunshine_hrs,
        evaporation  = evaporation,
        rain_today   = 1 if rainfall_mm > 0.5 else 0,
        weather_icon = weather_icon,
        weather_desc = weather_desc,
        weather_type = weather_type,
    )


@app.post("/api/predict", response_model=PredictionResponse, tags=["Prediction"])
def predict(weather: WeatherInput):
    """Predict whether it will rain tomorrow."""
    try:
        obs = weather.model_dump(exclude={"threshold"})
        result = predict_single(obs, threshold=weather.threshold)
    except FileNotFoundError:
        raise HTTPException(status_code=503, detail="Model not trained yet.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return PredictionResponse(
        location        = weather.Location,
        rain_tomorrow   = result["label"],
        prediction      = result["prediction"],
        probability     = result["probability"],
        probability_pct = f"{round(result['probability'] * 100, 1)}%",
        threshold_used  = weather.threshold,
    )


@app.get("/api/metrics", tags=["Model Info"])
def get_metrics():
    """Return model evaluation metrics."""
    path = os.path.join(BASE_DIR, "outputs", "metrics.json")
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Metrics not found.")
    with open(path) as f:
        return json.load(f)


@app.get("/api/plots", tags=["Model Info"])
def list_plots():
    """Return available plot URLs."""
    eda_dir   = os.path.join(outputs_dir, "eda")
    model_dir = os.path.join(outputs_dir, "model")

    eda_plots   = [f"/outputs/eda/{f}"   for f in os.listdir(eda_dir)   if f.endswith(".png")] if os.path.exists(eda_dir)   else []
    model_plots = [f"/outputs/model/{f}" for f in os.listdir(model_dir) if f.endswith(".png")] if os.path.exists(model_dir) else []

    return {"eda": sorted(eda_plots), "model": sorted(model_plots)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.app:app", host="0.0.0.0", port=8000, reload=True)
