from agent import ReActAgent


def main():
    print("=" * 50)
    print("ReAct 天气查询 Agent")
    print("输入 'quit' 退出，输入 'clear' 清空历史")
    print("=" * 50)
    
    agent = ReActAgent()
    
    while True:
        user_input = input("\n你：").strip()
        
        if not user_input:
            continue
        
        if user_input.lower() == "quit":
            print("再见")
            break
        
        if user_input.lower() == "clear":
            agent.clear_history()
            continue
        
        print("\n[开始处理...]")
        response = agent.run(user_input)
        print(f"\nAgent：{response}")


if __name__ == "__main__":
    main()