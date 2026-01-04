"""
Main CLI entry point for MCP Agents Project
"""

import asyncio
import argparse
from dotenv import load_dotenv
from src.agents.mcp_agents import (
    create_fetch_mcp_server,
    create_memory_mcp_server,
    create_brave_search_mcp_server,
    create_mcp_agent,
    list_mcp_tools,
)
from agents import Runner, trace

load_dotenv(override=True)


async def demo_fetch_mcp():
    """Demonstrate Fetch MCP server"""
    print("=== Fetch MCP Server Demo ===\n")
    
    server = create_fetch_mcp_server()
    tools = await list_mcp_tools(server)
    
    print("Available tools:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")
    
    # Create agent with Fetch MCP
    agent = create_mcp_agent(
        name="Web Fetcher",
        instructions="You can fetch web pages and extract their content.",
        mcp_servers=[server],
    )
    
    with trace("Fetch Demo"):
        result = await Runner.run(agent, "Fetch the content from https://example.com")
        print(f"\nResult: {result.final_output}")


async def demo_memory_mcp():
    """Demonstrate Memory MCP server"""
    print("\n=== Memory MCP Server Demo ===\n")
    
    server = create_memory_mcp_server("demo")
    tools = await list_mcp_tools(server)
    
    print("Available tools:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")
    
    # Create agent with Memory MCP
    agent = create_mcp_agent(
        name="Memory Agent",
        instructions="You use your entity tools as a persistent memory to store and recall information.",
        mcp_servers=[server],
    )
    
    with trace("Memory Demo"):
        result = await Runner.run(
            agent,
            "My name is Alice. I'm a software engineer working on AI agents."
        )
        print(f"\nResult: {result.final_output}")
        
        # Recall information
        result2 = await Runner.run(agent, "What do you know about me?")
        print(f"\nRecall Result: {result2.final_output}")


async def demo_brave_search():
    """Demonstrate Brave Search MCP server"""
    print("\n=== Brave Search MCP Server Demo ===\n")
    
    try:
        server = create_brave_search_mcp_server()
        tools = await list_mcp_tools(server)
        
        print("Available tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        
        # Create agent with Brave Search
        agent = create_mcp_agent(
            name="Researcher",
            instructions="You can search the web for information and summarize findings.",
            mcp_servers=[server],
        )
        
        with trace("Brave Search Demo"):
            result = await Runner.run(
                agent,
                "Search for the latest news on AI agents and summarize the top 3 stories."
            )
            print(f"\nResult: {result.final_output}")
    except ValueError as e:
        print(f"Error: {e}")
        print("Please set BRAVE_API_KEY in your .env file")


async def demo_accounts():
    """Demonstrate Accounts MCP server"""
    print("\n=== Accounts MCP Server Demo ===\n")
    print("This demo requires the accounts_server.py to be runnable.")
    print("Use the trading_floor service for a complete trading simulation.")


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description="MCP Agents Project - Model Context Protocol Demo")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    subparsers.add_parser("fetch", help="Demo Fetch MCP server")
    subparsers.add_parser("memory", help="Demo Memory MCP server")
    subparsers.add_parser("brave", help="Demo Brave Search MCP server")
    subparsers.add_parser("accounts", help="Demo Accounts MCP server")
    subparsers.add_parser("all", help="Run all demos")
    
    args = parser.parse_args()
    
    if args.command == "fetch":
        asyncio.run(demo_fetch_mcp())
    elif args.command == "memory":
        asyncio.run(demo_memory_mcp())
    elif args.command == "brave":
        asyncio.run(demo_brave_search())
    elif args.command == "accounts":
        asyncio.run(demo_accounts())
    elif args.command == "all":
        asyncio.run(demo_fetch_mcp())
        asyncio.run(demo_memory_mcp())
        asyncio.run(demo_brave_search())
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

