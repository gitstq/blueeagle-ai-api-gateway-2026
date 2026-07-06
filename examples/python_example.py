"""
BlueEagle AI Gateway - Python Example
======================================
使用OpenAI SDK通过蓝鹰AI网关调用GPT-4o

Using OpenAI SDK to call GPT-4o via BlueEagle AI Gateway
"""

from openai import OpenAI

# 初始化客户端 | Initialize client
# 只需将 base_url 替换为蓝鹰网关地址即可
# Just replace base_url with BlueEagle gateway address
client = OpenAI(
    api_key="YOUR_API_KEY",           # 替换为你的蓝鹰API Key | Replace with your BlueEagle API Key
    base_url="https://ahg.codes/v1"    # 蓝鹰AI网关地址 | BlueEagle AI Gateway URL
)

# --- 示例1：基础对话 | Example 1: Basic Chat ---
print("=== 基础对话 | Basic Chat ===")

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello! What is BlueEagle AI Gateway?"}
    ],
    max_tokens=1024,
    temperature=0.7
)

print(f"回复 | Response: {response.choices[0].message.content}")
print(f"消耗 | Usage: {response.usage}")
print(f"模型 | Model: {response.model}")


# --- 示例2：流式响应 | Example 2: Streaming ---
print("\n=== 流式响应 | Streaming ===")

stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "用中文介绍一下AI大模型中转站的优势。"}
    ],
    stream=True  # 启用流式输出 | Enable streaming
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)

print()


# --- 示例3：调用Claude | Example 3: Call Claude ---
print("\n=== 调用Claude | Call Claude ===")

response = client.chat.completions.create(
    model="claude-3.5-sonnet",
    messages=[
        {"role": "user", "content": "Explain quantum computing in simple terms."}
    ],
    max_tokens=1024
)

print(f"Claude回复 | Claude Response: {response.choices[0].message.content}")


# --- 示例4：调用Gemini | Example 4: Call Gemini ---
print("\n=== 调用Gemini | Call Gemini ===")

response = client.chat.completions.create(
    model="gemini-2.5-pro",
    messages=[
        {"role": "user", "content": "What are the latest advances in AI?"}
    ],
    max_tokens=1024
)

print(f"Gemini回复 | Gemini Response: {response.choices[0].message.content}")


# --- 示例5：多轮对话 | Example 5: Multi-turn Conversation ---
print("\n=== 多轮对话 | Multi-turn ===")

messages = [
    {"role": "system", "content": "You are a coding assistant."},
    {"role": "user", "content": "What programming language is best for AI?"},
]

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages
)

assistant_reply = response.choices[0].message.content
print(f"助手 | Assistant: {assistant_reply}")

messages.append({"role": "assistant", "content": assistant_reply})
messages.append({"role": "user", "content": "Can you show me a simple example?"})

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages
)

print(f"助手 | Assistant: {response.choices[0].message.content}")
