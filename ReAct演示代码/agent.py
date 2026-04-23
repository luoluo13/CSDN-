from deepseek_client import DeepSeekClient


class ReActAgent:
    """
    ReAct风格Agent：用户提问 -> AI思考是否调用工具 -> 执行工具 -> AI总结回答
    """
    
    def __init__(self):
        self.client = DeepSeekClient()
        self.messages = []
        self.max_iterations = 5
    
    def run(self, user_input: str) -> str:
        """
        处理用户输入，完成一轮对话
        """
        # 添加用户消息
        self.messages.append({"role": "user", "content": user_input})
        
        for i in range(self.max_iterations):
            print(f"\n--- 第{i+1}轮交互 ---")
            
            # 调用DeepSeek
            response = self.client.chat(self.messages, use_tools=True)
            
            if "error" in response:
                return f"API调用失败：{response['error']}"
            
            choice = response["choices"][0]
            message = choice["message"]
            
            # 情况1：AI直接回答，不需要工具
            if message.get("content") and not message.get("tool_calls"):
                print(f"[AI直接回答] {message['content']}")
                self.messages.append({
                    "role": "assistant",
                    "content": message["content"]
                })
                return message["content"]
            
            # 情况2：AI要求调用工具
            if message.get("tool_calls"):
                print(f"[AI决定调用工具] {len(message['tool_calls'])}个")
                
                # 先把AI的思考过程加入上下文
                self.messages.append({
                    "role": "assistant",
                    "content": message.get("content", ""),
                    "tool_calls": message["tool_calls"]
                })
                
                # 执行每个工具调用
                for tool_call in message["tool_calls"]:
                    func_name = tool_call["function"]["name"]
                    print(f"[执行工具] {func_name}")
                    
                    # 执行本地工具
                    result = self.client.execute_tool(tool_call)
                    print(f"[工具返回] {result}")
                    
                    # 将工具结果加入上下文
                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call["id"],
                        "content": result
                    })
                
                # 继续循环，让AI基于工具结果生成最终回答
                continue
        
        return "交互次数已达上限"
    
    def clear_history(self):
        """
        清空对话历史
        """
        self.messages = []
        print("[系统] 对话历史已清空")