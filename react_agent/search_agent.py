from typing import List

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field
from tavily import TavilyClient

load_dotenv()


class Source(BaseModel):
    """Schema for a source used by agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response"""

    answer: str = Field(description="The agent's response to the query ")
    sources: List[Source] = Field(
        default_factory=list,
        description="The list of sources used by the agent to answer the question",
    )


llm = ChatOpenAI(model="gpt-4o")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Search for 3 job openings for AI engineer interns in Singapore."
                )
            ]
        }
    )
    # ✅ CORRECT: This is the parsed Python Object
    response_object = result["structured_response"]

    # Now you can use dot notation!
    print(f"Type: {type(response_object)}")  # <class 'your_script.AgentResponse'>
    print(f"Answer: {response_object.answer}")
    print(f"First Source: {response_object.sources[0].url}")


if __name__ == "__main__":
    main()
