#!/bin/bash
# =============================================
# BlueEagle AI Gateway - curl Examples
# =============================================
# 蓝鹰AI网关 curl 调用示例
# curl examples for BlueEagle AI Gateway
#
# 使用前请替换 YOUR_API_KEY 为你的实际API Key
# Replace YOUR_API_KEY with your actual API key
# =============================================

API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "=== 示例1：GPT-4o 基础对话 | Basic Chat ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello! What is BlueEagle AI Gateway?"}
    ],
    "max_tokens": 1024,
    "temperature": 0.7
  }' | python3 -m json.tool

echo ""
echo "=== 示例2：Claude 3.5 Sonnet ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3.5-sonnet",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ],
    "max_tokens": 1024
  }' | python3 -m json.tool

echo ""
echo "=== 示例3：Gemini 2.5 Pro ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "What are the latest advances in AI?"}
    ],
    "max_tokens": 1024
  }' | python3 -m json.tool

echo ""
echo "=== 示例4：流式响应 | Streaming ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "用中文介绍一下AI大模型中转站的优势。"}
    ],
    "stream": true
  }'

echo ""
echo "=== 示例5：查看可用模型 | List Models ==="
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool

echo ""
echo "Done! 🦅 BlueEagle AI Gateway - https://ahg.codes"
