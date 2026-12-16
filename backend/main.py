
from fastapi import FastAPI
from pydantic import BaseModel
from graph import graph
from langchain_core.messages import HumanMessage

app = FastAPI(title="AI Customer Support Agent API")


class ChatRequest(BaseModel):
    message: str
    thread_id: str = "customer_101"


@app.get("/")
def home():
    return {"message": "AI Customer Support Agent API is running"}


@app.post("/chat")
def chat(request: ChatRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    response = graph.invoke(
        {
            "messages": [
                HumanMessage(content=request.message)
            ]
        },
        config=config
    )

    answer = response["messages"][-1].content

    if isinstance(answer, list):
        answer = answer[0]["text"]

    return {"answer": answer}
