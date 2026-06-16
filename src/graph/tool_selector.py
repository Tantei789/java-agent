import json
from llm.llm_factory import get_llm


def select_tools(user_input):

    llm = get_llm()

    prompt = f"""
你是Agent路由器。

可用工具：

review
test
qa

规则：

如果用户要求Review代码：

返回

["review"]

如果用户要求生成JUnit测试：

返回

["test"]

如果用户要求：

Review并生成测试

Review代码并生成JUnit测试

Review下面代码并生成JUnit测试

返回

["review","test"]

如果用户询问Java知识：

返回

["qa"]

只允许返回JSON数组。

用户输入：

{user_input}
"""

    result = llm.invoke(prompt)

    print("Router返回：", result.content)

    try:
        return json.loads(result.content)

    except Exception:
        return ["qa"]