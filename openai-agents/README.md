# OpenAI Agents SDK + Pandex

A legal research agent on the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/), with Pandex connected as a remote MCP server through `MCPServerStreamableHttp`. The SDK lists the Pandex tools and runs the calls from your process.

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python agent.py "What does Article 17 GDPR give a data subject, and which judgments cite it most?"
```

Set `OPENAI_MODEL` to pick a model; without it the SDK's default is used.

```python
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
    agent = Agent(name="Legal researcher", instructions=..., mcp_servers=[pandex])
```

With the Responses API you can also hand the server to OpenAI as a hosted tool (`HostedMCPTool` with `server_url` and an `authorization` header); then OpenAI's servers make the calls.
