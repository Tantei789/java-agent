import json
import os


MEMORY_FILE = "src/memory/memory.json"


def _load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except Exception:
        return []


def _save_memory(data):

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )


def add_message(
        user,
        agent,
        task
):

    history = _load_memory()

    history.append(
        {
            "task": task,
            "user": user,
            "summary": agent[:150]
        }
    )

    if len(history) > 20:
        history = history[-20:]

    _save_memory(history)


def get_history():

    return _load_memory()


def clear_history():

    _save_memory([])


def show_memory():

    history = _load_memory()

    print("\n===== MEMORY =====")

    for item in history:

        print(f"任务类型：{item['task']}")
        print(f"用户：{item['user']}")
        print(f"Agent：{item['agent']}")
        print("-" * 50)

    print("==================\n")