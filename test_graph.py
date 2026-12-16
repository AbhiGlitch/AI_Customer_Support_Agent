from graph import graph
from langchain_core.messages import HumanMessage

response = graph.invoke({
    "messages": [
        HumanMessage(
            content="Create a support ticket for customer C101. The issue is my order is delayed."
        )
    ]
})

print(response["messages"][-1].content[0]["text"])