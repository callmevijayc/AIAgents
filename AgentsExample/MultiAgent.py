import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage,SystemMessage,AIMessage
from base64 import b64encode

load_dotenv()

model = init_chat_model('gpt-4.1-mini')

message = {
    'role':'user',
    'content':[
        { 'type':'text', 'text':'descripe AI'},
        { 'type':'image', 'url':'http://www.google.com'},
        { 'type':'image', 'base64': b64encode(open('logo.png','rb').read()).decode() , 'mime_type':'image/png'}
    ]

}
# user HumanMessage instead of setting role.
message1 =HumanMessage(
    content = [
        { 'type':'text', 'text':'descripe AI'},
        { 'type':'image', 'url':'http://www.google.com'},
        { 'type':'image', 'base64': b64encode(open('logo.png','rb').read()).decode() , 'mime_type':'image/png'}
    ]

)

response = model.invoke([message])
esponse = model.invoke([message1])
print(response)
