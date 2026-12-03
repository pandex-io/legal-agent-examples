"""Claude on the Messages API, with Pandex attached through the MCP connector.

Anthropic's servers connect to the Pandex MCP server and run the tool calls; your code
makes one request and gets the answer back.

    pip install anthropic
    export ANTHROPIC_API_KEY=sk-ant-...
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python main.py "Is a pre-ticked checkbox valid cookie consent under EU law?"
"""

import os
import sys

import anthropic

QUESTION = " ".join(sys.argv[1:]) or (
    "Is a pre-ticked checkbox valid consent for cookies under EU law? "
    "Quote the Court of Justice and give the ECLI."
)

client = anthropic.Anthropic()

with client.beta.messages.stream(
    model="claude-opus-5-5",
    max_tokens=16000,
    betas=["mcp-client-2025-11-20"],
    mcp_servers=[
        {
            "type": "url",
            "name": "pandex",
            "url": "https://api.pandex.io/mcp",
            "authorization_token": os.environ["PANDEX_API_KEY"],
        }
    ],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "pandex"}],
    system=(
        "You answer questions on the law with the Pandex tools. Quote the official wording, "
        "name each text by its id and article, and say when you could not find something."
    ),
    messages=[{"role": "user", "content": QUESTION}],
) as stream:
    message = stream.get_final_message()

for block in message.content:
    if block.type == "mcp_tool_use":
        print(f"[{block.name}] {block.input}", file=sys.stderr)
    elif block.type == "text":
        print(block.text, end="")
print()
if message.stop_reason == "refusal":
    sys.exit("declined")
