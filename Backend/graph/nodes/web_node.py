from agents.web_agent import WebAgent

web_agent = WebAgent()

def web_node(state):
    result = []

    for task in state['tasks']:

        response = web_agent.invoke(task)

        result.append({
            "task": task,
            "summary": response.summary,
            "sources": response.sources
        })

    return {
        "web_results": result
    }