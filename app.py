import os
from dotenv import load_dotenv
load_dotenv()

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")

load_dotenv()

import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#Prompt Template

prompt= ChatPromptTemplate.from_messages(
    [
        ("system","Hey you are an helpful assistant , Please respond to the question asked"),
        ("user","This is my question {question}")
    ]
)

#streamlit

st.title("Langchain With Ollama")

user_input = st.text_input("What question do you have in mind")

if user_input:
    llm = Ollama(model = "gemma:2b")
    output_parser = StrOutputParser()
    chain = prompt|llm|output_parser

    st.write(chain.invoke({user_input}))   
