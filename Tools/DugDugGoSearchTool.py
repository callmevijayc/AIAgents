from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
import os
load_dotenv()
from langchain.tools import tool

@tool('search_tool', description="DugDug go search")
def search_tool(query:str) -> str:
    dugdugGo = DuckDuckGoSearchRun()
    response = dugdugGo.invoke(query)
    return response

query = "what is AI"
print(f'{search_tool.invoke(query)}')