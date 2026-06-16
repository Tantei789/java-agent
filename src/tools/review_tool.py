from llm.llm_factory import get_llm
from memory.history_formatter import build_history_text


def review_code(code):

    llm = get_llm()

    history_text = build_history_text()

    prompt = f"""
你是一名资深Java架构师。

历史对话：

{history_text}

请从以下几个方面审查代码：

1. 空指针风险
2. 异常处理
3. 日志规范
4. Spring事务
5. 编码规范

代码：

{code}

请给出问题和改进建议。
"""

    result = llm.invoke(prompt)

    return result.content