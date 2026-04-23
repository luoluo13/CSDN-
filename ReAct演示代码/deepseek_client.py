import requests
import json
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL
from tools import TOOLS_REGISTRY


class DeepSeekClient:
    """
    封装DeepSeek API调用，支持Function Calling
    """
    
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
        self.tools = self._build_tools_schema()
    
    def _build_tools_schema(self):
        """
        将本地工具注册表转换为DeepSeek可用的tools格式
        """
        tools = []
        for name, info in TOOLS_REGISTRY.items():
            tools.append({
                "type": "function",
                "function": {
                    "name": name,
                    "description": info["description"],
                    "parameters": {
                        "type": "object",
                        "properties": info["parameters"],
                        "required": list(info["parameters"].keys())
                    }
                }
            })
        return tools
    
    def chat(self, messages: list, use_tools: bool = True) -> dict:
        """
        发送对话请求，返回AI响应
        """
        payload = {
            "model": "deepseek-chat",
            "messages": messages,
            "temperature": 0.7
        }
        
        if use_tools:
            payload["tools"] = self.tools
            payload["tool_choice"] = "auto"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def execute_tool(self, tool_call: dict) -> str:
        """
        执行AI请求调用的本地工具
        """
        func_name = tool_call["function"]["name"]
        arguments = json.loads(tool_call["function"]["arguments"])
        
        if func_name not in TOOLS_REGISTRY:
            return f"工具 {func_name} 不存在"
        
        tool_func = TOOLS_REGISTRY[func_name]["function"]
        result = tool_func(**arguments)
        return result