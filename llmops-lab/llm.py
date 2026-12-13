import os 
import time 
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


from dotenv import load_dotenv 
load_dotenv() 
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = os.getenv('GROQ_API_KEY')



llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)


def ask_llm(question:str)->dict :
    start_time = time.perf_counter()
    chat_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful assistant. Answer clearly and accurately. If you are not sure about something, say so."
        ),
        ("user", "{question}")
    ])
    llm_chain = chat_prompt|llm|StrOutputParser()
    latency_ms = round(
        (time.perf_counter()-start_time)*1000,2)

    return {
        "answer":llm_chain.invoke({'question':question}),
        "model":"groq_model",
        "latency_ms":latency_ms
    }
