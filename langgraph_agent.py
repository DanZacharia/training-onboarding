from typing import TypedDict
from openai import OpenAI
from langgraph.graph import StateGraph, END

client = OpenAI(base_url="http://localhost:4000", api_key="sk-local")
MODEL = "local-llama"

class AgentState(TypedDict):
    input: str
    intent: str
    output: str

def ask_model(prompt: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()

def classify(state: AgentState) -> dict:
    prompt = (
        "Classify the following user input as exactly one of: order_status, general. "
        "Reply with only the label.\n\nInput: " + state["input"]
    )
    return {"intent": ask_model(prompt)}

def tool_call(state: AgentState) -> dict:
    if "order_status" in state["intent"]:
        return {"output": "Mock tool result: Order #1234 is out for delivery."}
    return {"output": ""}

def respond(state: AgentState) -> dict:
    if state["output"]:
        return {}
    return {"output": ask_model(state["input"])}

graph = StateGraph(AgentState)
graph.add_node("classify", classify)
graph.add_node("tool_call", tool_call)
graph.add_node("respond", respond)
graph.set_entry_point("classify")
graph.add_edge("classify", "tool_call")
graph.add_edge("tool_call", "respond")
graph.add_edge("respond", END)
agent = graph.compile()

if __name__ == "__main__":
    result = agent.invoke({"input": "Where is my order #1234?", "intent": "", "output": ""})
    print(result["output"])