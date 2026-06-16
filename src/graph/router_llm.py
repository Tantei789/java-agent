from llm.llm_factory import get_llm


def classify_task(user_input):

    llm = get_llm()

    prompt = f"""
你是一个任务分类器。

请判断用户请求属于以下哪种类型：

review
test
qa

只返回一个单词。

用户请求：

{user_input}
"""

    result = llm.invoke(prompt)

    return result.content.strip().lower()