"""A legal research agent on the OpenAI Agents SDK, with Pandex as a remote MCP server.

    pip install openai-agents
    export OPENAI_API_KEY=sk-...
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python agent.py "Which articles of Book 7 of the Dutch Civil Code changed since 2020?"
"""

import asyncio
import os
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

QUESTION = " ".join(sys.argv[1:]) or (
    "What does Article 17 GDPR give a data subject, and which Court of Justice "
    "judgments cite it most? Quote the article and give the ids."
)


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="pandex",
        params={
            "url": "https://api.pandex.io/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
            "timeout": 60,
        },
        client_session_timeout_seconds=60,
        cache_tools_list=True,
    ) as pandex:
        agent = Agent(
            name="Legal researcher",
            instructions=(
                "You answer questions on the law with the Pandex tools. Quote the official "
                "wording, name each text by its id and article, and say when you could not "
                "find something."
            ),
            mcp_servers=[pandex],
            **({"model": os.environ["OPENAI_MODEL"]} if os.environ.get("OPENAI_MODEL") else {}),
        )
        result = await Runner.run(agent, QUESTION, max_turns=12)
        print(result.final_output)


asyncio.run(main())
