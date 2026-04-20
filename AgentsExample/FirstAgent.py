from langchain.agents import create_agent
from langchain.tools import tool
import requests
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY") 

@tool('get_weather', description='Get weather in specific city')
def get_weather(city:str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json()


agent = create_agent(
    model='gpt-4.1-mini',
    tools = [get_weather],
    system_prompt='You are a helpful weather assistant.'
   )

response = agent.invoke({
    'messages': [ 
        { 'role': 'user', 'content': 'What is the weather in london'}
    ]
})
print (f'response is {response}')
#print(f'response content {response(message)}')

