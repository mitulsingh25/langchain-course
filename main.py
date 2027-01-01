from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient
load_dotenv()

tavily = TavilyClient()

class Source(BaseModel):
    "Schema for source which agent will use"

    url:str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    "Schema for agent response with the answer source"

    answer:str = Field(description="The agent's answer for the query")
    sources:list[Source] = Field(default_factory=list, description="List of sources agent used to generate answers")

@tool
def search(query: str) -> str:
    """
    Tool that search over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for: {query}")
    return tavily.search(query=query)

llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools = tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="What is the time in Adelaide, Australia")})
    print(result)
if __name__ == "__main__":
    main()
