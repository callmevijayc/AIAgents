from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
from os import getenv
load_dotenv()
from langchain.tools import tool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_openai import ChatOpenAI


@tool('dugdug_go', description='dugduggo')
def dugdug_go(query:str)-> str:
    dugduggo = DuckDuckGoSearchRun()
    response = dugduggo.invoke(query)
    return response

@tool('wikipedia_search', description='wikipedia')
def wikipedia_search(query:str)-> str:
    wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
    response = wikipedia.invoke(query)
    return response

toolkit = [dugdug_go,wikipedia_search]
model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9, max_tokens=2048 ,use_previous_response_id=True, openai_api_key=getenv("OPENAI_API_KEY"))
model.bind_tools(toolkit)
query = "what is AI"
respnse = model.invoke(query)
print(f'{respnse}')
 