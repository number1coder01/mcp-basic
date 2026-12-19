# this lines allows applcn to be able to connect to multiple servers  
# Instead of manually creating separate clients and managing each server's 
# communication, you can configure multiple servers in one client.
from langchain_mcp_adapters.client import MultiServerMCPClient
# an agent to integrate all the tools
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio
# bcz several operations inside this func are async
async def main():
    # dictionary ki form mei configured multiple servers
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathserver.py"], ## Ensure correct absolute path
                "transport":"stdio", 
                # stdin -> client sends MCP requests 
                # stdout -> server sends MCP responses 
                # via TERMINAL
                # => client launches the Math Server, no need to start it yourself
            },
            "weather": {
                "url": "http://localhost:8000/mcp",  # Ensure server is running here
                "transport": "streamable_http",
                # here -> this specifies where the MCP server is already running 
                # Unlike STDIO, the client does not launch the weather 
                # server using a subprocess.
            }
        }
    )

    import os
    os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

    tools=await client.get_tools()
    model=ChatGroq(model="openai/gpt-oss-120b")
    agent=create_react_agent(
        model,tools
    )
    # ainvoke = Asynchronously invokes the LangGraph agent.
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]}
    )
    # math_response is a dictionary containing the agent's output.
    print("Math response:", math_response['messages'][-1].content)

    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what is the weather in Delhi?"}]}
    )
    print("Weather response:", weather_response['messages'][-1].content)
# This starts the Python event loop and executes your asynchronous main() function.
asyncio.run(main())
# when you do result = main() it doesnt print immediately
# Instead, result contains a coroutine object. 
# coroutine = A description of an asynchronous task that is ready to
# be executed, rather than the actual result of executing it.

# BUT Coroutine needs an event loop to execute it 
# Event loop : An event loop is the mechanism that schedules 
# and executes asynchronous tasks. 
# i.e. Instead of blocking the entire program while waiting, 
# asynchronous execution allows the event loop to manage other available tasks.