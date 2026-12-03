"""A legal research agent on the Claude Agent SDK, with Pandex as a remote MCP server.

    pip install claude-agent-sdk
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python agent.py "Which Hoge Raad decisions cite art. 6:162 BW most, and what does the article say?"
"""

import asyncio
import os
import sys

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
    query,
)

QUESTION = " ".join(sys.argv[1:]) or (
    "What did article 1382 of the French Code civil say on 1 January 2015, "
    "and where is that rule today? Quote the texts and give their ids."
)

options = ClaudeAgentOptions(
    mcp_servers={
        "pandex": {
            "type": "http",
            "url": "https://api.pandex.io/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
        }
    },
    # Only the Pandex tools: no files, no shell, no web.
    tools=[],
    allowed_tools=["mcp__pandex__*"],
    system_prompt=(
        "You answer questions on the law with the Pandex tools. Quote the official wording, "
        "name each text by its id and article, and say when you could not find something."
    ),
    max_turns=12,
)


async def main() -> None:
    async for message in query(prompt=QUESTION, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, ToolUseBlock):
                    print(f"[{block.name}] {block.input}", file=sys.stderr)
                elif isinstance(block, TextBlock):
                    print(block.text)
        elif isinstance(message, ResultMessage) and message.is_error:
            sys.exit(f"failed: {message.errors or message.result}")


asyncio.run(main())
