"""A LangChain agent with the Pandex MCP tools, loaded through langchain-mcp-adapters.

    pip install langchain langchain-mcp-adapters langchain-anthropic
    export ANTHROPIC_API_KEY=sk-ant-...
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python agent.py "What does § 823 BGB say, and which decisions cite it most?"

Any chat model LangChain knows works: set MODEL, e.g. MODEL=openai:gpt-4.1-mini
(with langchain-openai installed and OPENAI_API_KEY set).
"""

import asyncio
import os
import sys

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

QUESTION = " ".join(sys.argv[1:]) or (
    "Show article 7:658 of the Dutch Civil Code (employer's liability) and the "
    "Hoge Raad decisions that cite it most. Give the ECLIs."
)


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "pandex": {
                "transport": "streamable_http",
                "url": "https://api.pandex.io/mcp",
                "headers": {"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
            }
        }
    )
    tools = await client.get_tools()
    agent = create_agent(
        os.environ.get("MODEL", "anthropic:claude-opus-5-5"),
        tools,
        system_prompt=(
            "You answer questions on the law with the Pandex tools. Quote the official wording, "
            "name each text by its id and article, and say when you could not find something."
        ),
    )
    result = await agent.ainvoke({"messages": [{"role": "user", "content": QUESTION}]})
    for message in result["messages"]:
        for call in getattr(message, "tool_calls", None) or []:
            print(f"[{call['name']}] {call['args']}", file=sys.stderr)
    print(result["messages"][-1].text)


asyncio.run(main())
