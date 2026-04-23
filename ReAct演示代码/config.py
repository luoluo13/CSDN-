import os

# OpenWeatherMap API
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "填入你的api")
WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"

# DeepSeek API
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "填入你的api")
DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"