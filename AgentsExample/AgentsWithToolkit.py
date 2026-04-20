from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent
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


tookkit = [
    dugdug_go,wikipedia_search
]

agents = create_agent(  model='gpt-4.1-mini', tools=tookkit,   system_prompt='You are a helpful weather assistant.')
response = agents.invoke({
    'messages': [ 
        { 'role': 'user', 'content': 'What is the weather in london'}
    ]
})
print (f'response is {response}')