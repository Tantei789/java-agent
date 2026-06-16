from memory.chat_memory import get_history


def build_history_text():

    history = get_history()

    if not history:
        return ""

    texts = []

    for item in history:

        texts.append(
            f"""
任务类型：
{item['task']}

用户：
{item['user']}

历史结论：
{item['summary']}
"""
        )

    return "\n".join(texts)