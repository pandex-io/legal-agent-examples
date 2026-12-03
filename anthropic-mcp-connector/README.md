# Anthropic Messages API + Pandex (MCP connector)

With the [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector), Anthropic's servers connect to the Pandex MCP server and run the tool calls. Your code sends one request and gets the answer back; there is no tool loop to write.

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python main.py "Is a pre-ticked checkbox valid consent for cookies under EU law?"
```

The two parts of the request that attach Pandex:

```python
betas=["mcp-client-2025-11-20"],
mcp_servers=[{
    "type": "url",
    "name": "pandex",
    "url": "https://api.pandex.io/mcp",
    "authorization_token": os.environ["PANDEX_API_KEY"],
}],
tools=[{"type": "mcp_toolset", "mcp_server_name": "pandex"}],
```

The same works with curl; see the [connector docs](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector). The MCP connector is in beta and served on the Claude API.
