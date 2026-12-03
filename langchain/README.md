# LangChain + Pandex

A LangChain agent (`create_agent`) whose tools come from the Pandex MCP server through [`langchain-mcp-adapters`](https://github.com/langchain-ai/langchain-mcp-adapters).

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python agent.py "Show article 7:658 of the Dutch Civil Code and the Hoge Raad decisions that cite it most."
```

Any chat model LangChain knows works: set `MODEL`, for example `MODEL=openai:gpt-4.1-mini` with `langchain-openai` installed.

```python
client = MultiServerMCPClient({
    "pandex": {
        "transport": "streamable_http",
        "url": "https://api.pandex.io/mcp",
        "headers": {"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
    }
})
tools = await client.get_tools()
agent = create_agent("anthropic:claude-opus-5-5", tools)
```

For a retriever instead of an agent, call `POST https://api.pandex.io/v1/search` (see [`python-rest`](../python-rest)) and turn the hits into `Document`s: each hit carries its text, id, element, dates and official URL.
