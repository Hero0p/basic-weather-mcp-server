from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

async def main():
    # groq_client = ChatGroq(api_key=os.getenv("GROQ_API_KEY"))
    mcp_client = MultiServerMCPClient({
        "math" : {
            "command":"python",
            "args": ["mathserver.py"], # absolute path  might also contain folder name if needed
            "transport" : "stdio"
        },
        "weather" : {
            "url" : "http://localhost:8000", # make sure port is running i.e. weather.py
            "transport" : "streamable_http"
        }
    })
    

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    # tools = await mcp_client.get_tools()
    async with mcp_client.session("math") as session:
        tools = await load_mcp_tools(session)
    model = ChatGroq(model = "llama-3.1-8b-instant")
    agent = create_react_agent(model , tools)

    math_response = await agent.ainvoke({"messages" : [{"role" : "user" , "content" : "What is the 5 + 90?"}]})

    print("Math Response : ", math_response['messages'][-1].content)

asyncio.run(main())