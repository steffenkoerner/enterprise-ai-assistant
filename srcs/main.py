
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define shared state
class State(TypedDict):
    question: str
    answer: str
    category: str

def route_request(state: State):
    return state["category"]


# 2. Define nodes
def process_question(state: State):
    print("Processing question...")

    return {
        "answer": f"You asked: {state['question']}"
    }

def process_ask(state: State):
    print("Processing ask...")

def proess_order(state: State):
    print("Processing order...")


def generate_response(state: State):
    print("Generating response...")

    return {
        "answer": state["answer"] + " - This is my response."
    }


# 3. Build graph
builder = StateGraph(State)

builder.add_node("process", process_question)
builder.add_node("generate", generate_response)
builder.add_node("ask", process_ask)
builder.add_node("order", proess_order)

builder.add_edge(START, "process")
builder.add_conditional_edges("process", route_request, {
    "blub": "ask",
    "order": "order"
})
builder.add_edge("ask", "generate")
builder.add_edge("order", "generate")
builder.add_edge("generate", END)

# 4. Compile
graph = builder.compile()

# 5. Execute
result = graph.invoke({
    "question": "What is LangGraph?",
    "category": "blub",
    "answer": ""
})


print(result)

