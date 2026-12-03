# Vercel AI SDK + Pandex (TypeScript)

`generateText` with the Pandex MCP tools, through [`@ai-sdk/mcp`](https://ai-sdk.dev/docs/ai-sdk-core/mcp-tools).

```bash
npm install
export ANTHROPIC_API_KEY=sk-ant-...
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
npm start -- "Which articles of the Swiss Code of Obligations changed in 2025?"
```

```ts
const pandex = await createMCPClient({
  transport: {
    type: 'http',
    url: 'https://api.pandex.io/mcp',
    headers: { Authorization: `Bearer ${process.env.PANDEX_API_KEY}` },
  },
});

const { text } = await generateText({
  model: anthropic('claude-opus-5-5'),
  tools: await pandex.tools(),
  stopWhen: isStepCount(12),
  prompt: question,
});
```

Any AI SDK provider works in place of `@ai-sdk/anthropic`. In a Next.js route, use `streamText` the same way and close the client in `onFinish`. Call Pandex from the server: the API refuses requests from browser pages on other sites.
