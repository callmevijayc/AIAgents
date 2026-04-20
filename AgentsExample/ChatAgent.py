import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
import requests

from dataclasses import dataclass

load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY") 

"""format the response"""
@dataclass
class ResponseFormat:
    summary:str
    temperature_in_f : float
    temperature_in_c : float
    humidity:float


@tool('get_weather', description="get weather information")
def get_weather(city:str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json();

chat_models = init_chat_model(model='gpt-4.1-mini', temperature=0.3)
# save the conversation
checkpoint = InMemorySaver()
agent = create_agent(
    model=chat_models,
    tools=[get_weather],
    system_prompt='You are a helpful weather assistant',
    response_format=ResponseFormat,
    checkpointer=checkpoint
)
config = { 'configurable':{'thresd_id:1'}}
response = agent.invoke({
'messages': [
    {'role':'user', 'content': 'what is weather in london'}]
    

}, config=config)
print(response)