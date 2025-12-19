from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

load_dotenv()  # Load environment variables from .env file  
 
llm = ChatAnthropic(model="claude-sonnet-4-5-20250929")
response = llm.invoke("What is the meaning of Life?")
print(response)