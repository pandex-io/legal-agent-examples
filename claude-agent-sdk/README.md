# Claude Agent SDK + Pandex

A legal research agent on the [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk) with Pandex as a remote MCP server. The built-in file, shell and web tools are switched off, so the agent answers only from the official texts.

```bash
pip install -r requirements.txt
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python agent.py "What did article 1382 of the French Code civil say on 1 January 2015, and where is that rule today?"
```

The SDK runs Claude Code underneath; sign in with `claude` once or set `ANTHROPIC_API_KEY`.

The wiring is one entry in `mcp_servers`:

```python
mcp_servers={
    "pandex": {
        "type": "http",
        "url": "https://api.pandex.io/mcp",
        "headers": {"Authorization": f"Bearer {os.environ['PANDEX_API_KEY']}"},
    }
},
allowed_tools=["mcp__pandex__*"],
```

The tool calls go to stderr, the answer to stdout:

```
[mcp__pandex__get_document] {'id': 'Code civil', 'element': '1382', 'at': '2015-01-01', 'history': True, 'cases': False}
[mcp__pandex__get_document] {'id': 'Code civil', 'element': '1240', 'history': True, 'cases': False}
On 1 January 2015, article 1382 of the Code civil was the general rule on fault-based liability in tort ...
Today the same rule, word for word, is in article 1240, in force since 1 October 2016.
```
