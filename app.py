from typing import Literal
from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

class parameters(BaseModel):
    message: str
    style: Literal["formal", "casual", "technical"] = "casual"

@app.get("/")
def read_root():
    return {"response": "Hello, welcome to the fastapi & langchain project"}

@app.post("/chat")
def chat(item: parameters):
    style_prompts = {
    "formal": "You are a formal assistant. Respond professionally.",
    "casual": "You are a casual assistant. Respond in a friendly way.",
    "technical": "You are a technical assistant. Respond with technical depth."
    }

    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    messages = [
        SystemMessage(content=style_prompts[item.style]),
        HumanMessage(content=item.message),
    ]
    response = model.invoke(messages)
    return {"response": response.content, "style": item.style}
