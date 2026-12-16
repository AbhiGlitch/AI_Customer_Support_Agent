from graph import graph
from langchain_core.messages import HumanMessage

config = {
    "configurable": {
        "thread_id": "customer_101"
    }
}

response1 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="My order ID is 101.")
        ]
    },
    config=config
)

response2 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="What is its delivery status?")
        ]
    },
    config=config
)

print(response2["messages"][-1].content)