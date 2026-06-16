from llm.llm_factory import get_llm
from memory.history_formatter import build_history_text


def java_qa(question):

    llm = get_llm()

    history_text = build_history_text()

    print("\n===== MEMORY =====")
    print(history_text)
    print("==================\n")

    prompt = f"""
你是一名资深Java开发专家。

下面是历史对话：

{history_text}

规则：

1. 必须结合历史对话理解上下文
2. 如果用户使用：
   它
   这个
   那个
   这个方案
   那个方案
   那ConcurrentHashMap呢
   它和Hashtable呢

   必须根据历史记录推断用户指代的对象

3. 如果历史记录中存在相关内容：
   优先基于历史上下文回答

4. 不要说：
   没有历史记录
   历史上下文为空
   无法获取上下文

5. 直接回答问题

当前问题：

{question}
"""

    result = llm.invoke(prompt)

    return result.content