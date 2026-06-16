from graph.agent_graph import agent


def main():

    print("Java Agent 已启动")
    print("输入 exit 退出\n")

    while True:

        text = input("你：")

        if text.lower() == "exit":
            break

        result = agent.invoke(
            {
                "user_input": text
            }
        )

        print("\nAgent：")
        print(result["result"])
        print()


if __name__ == "__main__":
    main()