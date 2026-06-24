from langgraph.constants import Send


def route_tasks(state):

    return [
        Send(
            "web_worker",
            {
                "task": task["task"] if isinstance(task, dict) else task,
            }
        )
        for task in state["tasks"]
    ]