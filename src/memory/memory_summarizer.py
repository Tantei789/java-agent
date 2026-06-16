from llm.llm_factory import get_llm


def summarize(text):

    llm = get_llm()

    prompt = f"""
请将下面内容压缩成100字以内知识摘要：

{text}
"""

    result = llm.invoke(prompt)

    return result.content