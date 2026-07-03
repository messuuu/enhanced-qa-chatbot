import streamlit as st
import openai
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

import os
from dotenv import load_dotenv
load_dotenv()
os.environ["Langchain_api"] = os.getenv("Langchain_api")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"]="Enhanced-Q-A-Chatbot"

store={}

def get_session_history(session_id:str)->BaseChatMessageHistory:
    if session_id not in store:
        store[session_id]=ChatMessageHistory()
    return store[session_id]

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that answers questions "),
        ("human", "{question}"),
        
    ]
)
def generate_response(question,engine,temperature,max_tokens,session_id="default"):
    llm=Ollama(model=engine)
    output=StrOutputParser()
    chain=prompt|llm|output
    config = {"configurable": {"session_id": session_id}}
    with_message_history=RunnableWithMessageHistory(chain,get_session_history)
    response = with_message_history.invoke({"question": question},config=config)
    return response