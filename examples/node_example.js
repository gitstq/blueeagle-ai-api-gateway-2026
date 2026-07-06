/**
 * BlueEagle AI Gateway - Node.js Example
 * =======================================
 * 使用OpenAI SDK通过蓝鹰AI网关调用AI模型
 *
 * Using OpenAI SDK to call AI models via BlueEagle AI Gateway
 */

import OpenAI from "openai";

// 初始化客户端 | Initialize client
const client = new OpenAI({
  apiKey: "YOUR_API_KEY",           // 替换为你的蓝鹰API Key | Replace with your BlueEagle API Key
  baseURL: "https://ahg.codes/v1"   // 蓝鹰AI网关地址 | BlueEagle AI Gateway URL
});

// --- 示例1：基础对话 | Example 1: Basic Chat ---
console.log("=== 基础对话 | Basic Chat ===");

const response = await client.chat.completions.create({
  model: "gpt-4o",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Hello! What is BlueEagle AI Gateway?" }
  ],
  max_tokens: 1024,
  temperature: 0.7
});

console.log("回复 | Response:", response.choices[0].message.content);
console.log("消耗 | Usage:", response.usage);
console.log("模型 | Model:", response.model);

// --- 示例2：流式响应 | Example 2: Streaming ---
console.log("\n=== 流式响应 | Streaming ===");

const stream = await client.chat.completions.create({
  model: "gpt-4o",
  messages: [
    { role: "user", content: "用中文介绍一下AI大模型中转站的优势。" }
  ],
  stream: true
});

for await (const chunk of stream) {
  const content = chunk.choices[0]?.delta?.content;
  if (content) {
    process.stdout.write(content);
  }
}
console.log();

// --- 示例3：调用Claude | Example 3: Call Claude ---
console.log("\n=== 调用Claude | Call Claude ===");

const claudeResponse = await client.chat.completions.create({
  model: "claude-3.5-sonnet",
  messages: [
    { role: "user", content: "Explain quantum computing in simple terms." }
  ],
  max_tokens: 1024
});

console.log("Claude回复 | Claude Response:", claudeResponse.choices[0].message.content);

// --- 示例4：调用Gemini | Example 4: Call Gemini ---
console.log("\n=== 调用Gemini | Call Gemini ===");

const geminiResponse = await client.chat.completions.create({
  model: "gemini-2.5-pro",
  messages: [
    { role: "user", content: "What are the latest advances in AI?" }
  ],
  max_tokens: 1024
});

console.log("Gemini回复 | Gemini Response:", geminiResponse.choices[0].message.content);

// --- 示例5：多轮对话 | Example 5: Multi-turn Conversation ---
console.log("\n=== 多轮对话 | Multi-turn ===");

const messages = [
  { role: "system", content: "You are a coding assistant." },
  { role: "user", content: "What programming language is best for AI?" }
];

const turn1 = await client.chat.completions.create({
  model: "gpt-4o",
  messages
});

const assistantReply = turn1.choices[0].message.content;
console.log("助手 | Assistant:", assistantReply);

messages.push({ role: "assistant", content: assistantReply });
messages.push({ role: "user", content: "Can you show me a simple example?" });

const turn2 = await client.chat.completions.create({
  model: "gpt-4o",
  messages
});

console.log("助手 | Assistant:", turn2.choices[0].message.content);
