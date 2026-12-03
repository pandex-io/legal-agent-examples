// A legal research agent on the Vercel AI SDK, with Pandex as a remote MCP server.
//
//   npm install
//   export ANTHROPIC_API_KEY=sk-ant-...
//   export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
//   npm start -- "What does article 6:162 of the Dutch Civil Code say?"

import { anthropic } from '@ai-sdk/anthropic';
import { createMCPClient } from '@ai-sdk/mcp';
import { generateText, isStepCount } from 'ai';

const question =
  process.argv.slice(2).join(' ') ||
  'Which articles of the Swiss Code of Obligations changed in 2025? ' +
    'List them with the day each change took effect.';

const pandex = await createMCPClient({
  transport: {
    type: 'http',
    url: 'https://api.pandex.io/mcp',
    headers: { Authorization: `Bearer ${process.env.PANDEX_API_KEY}` },
  },
});

try {
  const { text, steps } = await generateText({
    model: anthropic('claude-opus-5-5'),
    tools: await pandex.tools(),
    stopWhen: isStepCount(12),
    system:
      'You answer questions on the law with the Pandex tools. Quote the official wording, ' +
      'name each text by its id and article, and say when you could not find something.',
    prompt: question,
  });
  for (const step of steps) {
    for (const call of step.toolCalls) console.error(`[${call.toolName}] ${JSON.stringify(call.input)}`);
  }
  console.log(text);
} finally {
  await pandex.close();
}
