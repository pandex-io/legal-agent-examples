# LlamaIndex + Pandex

A LlamaIndex `FunctionAgent` whose tools come from the Pandex MCP server through [`llama-index-tools-mcp`](https://pypi.org/project/llama-index-tools-mcp/).

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python agent.py "What does article 6:162 of the Dutch Civil Code say, and which Hoge Raad decisions cite it most?"
```

```python
client = BasicMCPClient(
    "https://api.pandex.io/mcp",
    headers={"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
)
tools = await McpToolSpec(client=client).to_tool_list_async()
agent = FunctionAgent(tools=tools, llm=Anthropic(model="claude-opus-5-5"))
```

Any LlamaIndex LLM with function calling works in place of `Anthropic`.
