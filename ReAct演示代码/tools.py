import requests
import json
from config import WEATHER_API_KEY, WEATHER_API_URL

def get_weather(city: str) -> str:
    """
    天气查询工具，返回格式化的天气信息字符串
    """
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric",
        "lang": "zh_cn"
    }
    try:
        response = requests.get(WEATHER_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        city_name = data.get("name", city)
        temp = data["main"].get("temp")
        feels_like = data["main"].get("feels_like")
        humidity = data["main"].get("humidity")
        weather_desc = data["weather"][0].get("description", "未知")
        
        return (
            f"{city_name}当前天气：{weather_desc}，"
            f"气温{temp}℃，体感温度{feels_like}℃，湿度{humidity}%"
        )
    except Exception as e:
        return f"查询天气失败：{str(e)}"


# 工具注册表，供AI调用
TOOLS_REGISTRY = {
    "get_weather": {
        "description": "查询指定城市的当前天气信息",
        "parameters": {
            "city": {
                "type": "string",
                "description": "城市名称，如北京、上海、London等"
            }
        },
        "function": get_weather
    }
}