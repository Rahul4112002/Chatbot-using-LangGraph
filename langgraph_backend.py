# ================================
# Backend: langgraph_backend.py
# ================================

from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq   
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import re

load_dotenv()

llm = ChatGroq(model="deepseek-r1-distill-llama-70b", temperature=0.7)

class ChatState(TypedDict):
    # "messages" will hold conversation (user + assistant)
    messages: Annotated[list[BaseMessage], add_messages]
    
def chat_node(state: ChatState):
    # Take conversation history
    messages = state['messages']
    # Pass it to Groq LLM
    response = llm.invoke(messages)
    # Add assistant’s reply to state
    cleaned_text = re.sub(r"<think>.*?</think>", "", response.content, flags=re.DOTALL).strip()

    # Return assistant’s reply (without think)
    response.content = cleaned_text
    
    return {"messages": [response]}

checkpointer = InMemorySaver()

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)   # Node for chat
graph.add_edge(START, "chat_node")       # Start → chat
graph.add_edge("chat_node", END)         # chat → End

# Compile chatbot with persistence
chatbot = graph.compile(checkpointer=checkpointer)