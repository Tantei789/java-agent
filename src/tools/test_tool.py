from llm.llm_factory import get_llm
from memory.history_formatter import build_history_text


def generate_test(code):

    llm = get_llm()

    history_text = build_history_text()

    prompt = f"""
你是一名资深Java测试开发工程师。

历史对话：

{history_text}

请根据下面代码生成JUnit5单元测试。

要求：

1. 使用JUnit5
2. 测试正常场景
3. 测试异常场景
4. 测试边界场景
5. 输出完整可运行代码

代码：

{code}

请直接输出完整测试代码。
"""

    result = llm.invoke(prompt)

    return result.content