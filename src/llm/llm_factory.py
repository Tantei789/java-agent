from langchain_ollama import ChatOllama


def get_llm():
    """
    获取本地Qwen模型
    """

    return ChatOllama(
        model="qwen3:4b",
    )