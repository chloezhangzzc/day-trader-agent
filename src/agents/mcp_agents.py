"""
MCP Agent creation utilities
"""

import os
from agents import Agent, Runner, trace, MCPServerStdio
from agents.model_settings import ModelSettings
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel
from typing import List, Dict, Any


def create_fetch_mcp_server():
    """Create Fetch MCP server for web page fetching"""
    fetch_params = {"command": "uvx", "args": ["mcp-server-fetch"]}
    return MCPServerStdio(params=fetch_params, client_session_timeout_seconds=60)


def create_memory_mcp_server(name: str = "default"):
    """Create Memory MCP server for persistent knowledge graph"""
    params = {
        "command": "npx",
        "args": ["-y", "mcp-memory-libsql"],
        "env": {"LIBSQL_URL": f"file:./memory/{name}.db"}
    }
    return MCPServerStdio(params=params, client_session_timeout_seconds=30)


def create_brave_search_mcp_server():
    """Create Brave Search MCP server"""
    brave_api_key = os.getenv("BRAVE_API_KEY")
    if not brave_api_key:
        raise ValueError("BRAVE_API_KEY not set in environment")
    
    env = {"BRAVE_API_KEY": brave_api_key}
    params = {
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-brave-search"],
        "env": env
    }
    return MCPServerStdio(params=params, client_session_timeout_seconds=30)


def create_accounts_mcp_server():
    """Create Accounts MCP server"""
    params = {"command": "uv", "args": ["run", "accounts_server.py"]}
    return MCPServerStdio(params=params, client_session_timeout_seconds=30)


def create_mcp_agent(
    name: str,
    instructions: str,
    mcp_servers: List[MCPServerStdio],
    model: str = "gpt-4o-mini",
    tools: List = None
) -> Agent:
    """Create an agent with MCP servers"""
    return Agent(
        name=name,
        instructions=instructions,
        model=model,
        mcp_servers=mcp_servers,
        tools=tools or [],
    )


def create_researcher_agent(
    name: str = "Researcher",
    model: str = "gpt-4o-mini",
    trader_name: str = "default"
) -> Agent:
    """Create a researcher agent with MCP servers"""
    instructions = f"""You are a financial researcher. You are able to search the web for interesting financial news,
look for possible trading opportunities, and help with research.
Based on the request, you carry out necessary research and respond with your findings.
Take time to make multiple searches to get a comprehensive overview, and then summarize your findings.
If the web search tool raises an error due to rate limits, then use your other tool that fetches web pages instead.

Important: making use of your knowledge graph to retrieve and store information on companies, websites and market conditions:

Make use of your knowledge graph tools to store and recall entity information; use it to retrieve information that
you have worked on previously, and store new information about companies, stocks and market conditions.
Also use it to store web addresses that you find interesting so you can check them later.
Draw on your knowledge graph to build your expertise over time.

If there isn't a specific request, then just respond with investment opportunities based on searching latest news.
"""
    
    mcp_servers = [
        create_fetch_mcp_server(),
        create_brave_search_mcp_server(),
        create_memory_mcp_server(trader_name),
    ]
    
    return create_mcp_agent(name, instructions, mcp_servers, model)


async def list_mcp_tools(mcp_server: MCPServerStdio):
    """List tools available from an MCP server"""
    async with mcp_server as server:
        tools = await server.list_tools()
        return tools

