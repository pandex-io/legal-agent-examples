"""A LlamaIndex agent with the Pandex MCP tools, through llama-index-tools-mcp.

    pip install llama-index-core llama-index-tools-mcp llama-index-llms-anthropic
    export ANTHROPIC_API_KEY=sk-ant-...
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python agent.py "Quote Article 6(1) ECHR and name the judgments that cite it most."

Any LlamaIndex LLM with function calling works in place of Anthropic.
"""

import asyncio
import os
import sys

from llama_index.core.agent.workflow import FunctionAgent, ToolCall
from llama_index.llms.anthropic import Anthropic
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

QUESTION = " ".join(sys.argv[1:]) or (
    "What does article 6:162 of the Dutch Civil Code say, and which Hoge Raad "
    "decisions cite it most? Quote the article and give the ECLIs."
)


async def main() -> None:
    client = BasicMCPClient(
        "https://api.pandex.io/mcp",
        headers={"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
        timeout=60,
    )
    tools = await McpToolSpec(client=client).to_tool_list_async()

    agent = FunctionAgent(
        tools=tools,
        llm=Anthropic(model="claude-opus-5-5", max_tokens=16000),
        system_prompt=(
            "You answer questions on the law with the Pandex tools. Quote the official wording, "
            "name each text by its id and article, and say when you could not find something."
        ),
    )
    handler = agent.run(QUESTION)
    async for event in handler.stream_events():
        if isinstance(event, ToolCall):
            print(f"[{event.tool_name}] {event.tool_kwargs}", file=sys.stderr)
    print(await handler)


asyncio.run(main())
