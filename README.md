# Legal agent examples

Small, runnable examples of AI agents that read official law and case law through [Pandex](https://www.pandex.io): legislation and court decisions from 25 countries and the EU, every past version of a law with its dates, citations linked, taken from the official sources and updated nightly.

Pandex is a REST API and a remote MCP server, so it plugs into any agent framework that speaks either.

```bash
claude mcp add --transport http pandex https://api.pandex.io/mcp --header "Authorization: Bearer YOUR_KEY"
```

- **MCP server:** `https://api.pandex.io/mcp` (streamable HTTP, header `Authorization: Bearer YOUR_KEY`)
- **REST API:** `https://api.pandex.io`, reference in [/openapi.json](https://api.pandex.io/openapi.json)
- **Free key:** [pandex.io/key](https://www.pandex.io/key)
- **Docs:** [docs.pandex.io](https://docs.pandex.io)
- **Coverage, per source:** [pandex.io/coverage](https://www.pandex.io/coverage)

## Examples

| Folder | What it shows |
|---|---|
| [`python-rest`](python-rest) | Plain Python over REST: search a law, read the version in force on a date, follow citations. No LLM. |
| [`check-citations`](check-citations) | Check every citation in a brief: does the decision exist, does the law have that article, did the wording change since the brief's date. No LLM. |
| [`claude-agent-sdk`](claude-agent-sdk) | Claude Agent SDK (Python) with Pandex as a remote MCP server. |
| [`anthropic-mcp-connector`](anthropic-mcp-connector) | Anthropic Messages API with the MCP connector: Anthropic's servers call Pandex for you. |
| [`openai-agents`](openai-agents) | OpenAI Agents SDK with `MCPServerStreamableHttp`. |
| [`langchain`](langchain) | LangChain agent with tools from `langchain-mcp-adapters`. |
| [`llamaindex`](llamaindex) | LlamaIndex `FunctionAgent` with tools from `llama-index-tools-mcp`. |
| [`vercel-ai-sdk`](vercel-ai-sdk) | Vercel AI SDK (TypeScript) with `@ai-sdk/mcp`. |

Every example reads `PANDEX_API_KEY` from the environment. The LLM examples also need a key for their model provider.

## The tools an agent gets

| MCP tool | REST endpoint | What it does |
|---|---|---|
| `search` | `POST /v1/search` | Passages by words, by meaning or both, in any language held. A citation (`art. 6:162 BW`, `§ 823 BGB`, an ECLI) is answered with that text. |
| `get_document` | `POST /v1/document` | A law, one article or a decision in its official wording, also as it stood on a past date. |
| `get_outline` | `POST /v1/outline` | The structure of a long law. |
| `get_citations` | `POST /v1/citations` | What cites an article or a decision, the leading ones first, and what it cites. |
| `get_changes` | `POST /v1/changes` | What changed in a law, or in the laws of a source or country, with the day. |
| `list_sources` | `GET /v1/sources` | What is loaded, per jurisdiction and institution. |

## Terms

The legal texts come from official publications and remain the publishers'. They are not the authentic versions, and nothing here is legal advice. The code in this repository is under the MIT licence.
