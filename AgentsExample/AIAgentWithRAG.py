import os
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chat_models import init_chat_model
import requests

@tool('weather_search', description="weather search")
def weather_search(city:str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json();


@tool("rag_search", description="read from RAG")
def rag_search(query:str) -> str:
    # create connection
    db_path = "../RAG/chroma_db"
    embedding = OpenAIEmbeddings(model = "text-embedding-3-small",
                                  openai_api_key=os.getenv("OPENAI_API_KEY")  )
    cromadb_con= Chroma(collection_name="chroma-db-collection", embedding_function=embedding, persist_directory=db_path)

    # search from RAG
    rel_doc=cromadb_con.similarity_search(query=query, k=2)
    rel_doc_content = "\n".join([doc.page_content for doc in rel_doc])
    return rel_doc_content

 

chat_models = init_chat_model(model='gpt-4.1-mini', temperature=0.3)
agent = create_agent(model=chat_models,tools=[rag_search,weather_search])
response = agent.invoke({
'messages': [
    {'role':'user', 'content': 'what is weather in london'}]
})
print(f' response {response }')

response = agent.invoke({
'messages': [
    {'role':'user', 'content': 'what is RAG'}]

})
print(f' response {response }')
