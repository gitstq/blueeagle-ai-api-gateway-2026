<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

**全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型**

**The Unified API Gateway for World-Class AI Models**

> 🌍 One API Key → All AI Models | 0.09x Official Pricing | 100% Native Account Pool

[![Official Site](https://img.shields.io/badge/官网-ahg.codes-blue?logo=global&logoColor=white)](https://ahg.codes)
[![Pricing](https://img.shields.io/badge/消耗倍率-0.09x-green?logo=tag&logoColor=white)](https://ahg.codes)
[![Recharge](https://img.shields.io/badge/充值比例-1%3A1-orange?logo=currency-usd&logoColor=white)](https://ahg.codes)
[![Native Pool](https://img.shields.io/badge/号池-100%25原生官方-purple?logo=verified&logoColor=white)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/接口-OpenAI兼容-00AAFF?logo=openai&logoColor=white)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/测试-免费额度-yellow?logo=gift&logoColor=white)](https://ahg.codes)

**一句话描述 | One-Line Pitch**

> 充1元用1美元官方额度，仅0.09x价格，原生号池零掺假，OpenAI接口零迁移。
>
> Recharge ¥1 → Get $1 official quota. Only 0.09x of official pricing. 100% native accounts. OpenAI-compatible API. Zero migration.

[🚀 立即开始使用 | Start Now](https://ahg.codes) · [💰 查看定价 | Pricing](https://ahg.codes) · [📋 文档 | Docs](https://ahg.codes)

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关**是一个高质量的AI大模型API中转服务，致力于为开发者和企业提供**最便宜、最稳定、最安全**的AI模型调用方案。

**BlueEagle AI Gateway** is a premium AI model API proxy service dedicated to providing developers and enterprises with the **most affordable, stable, and secure** AI model access.

### 为什么选择蓝鹰？ | Why BlueEagle?

| 指标 | 蓝鹰AI网关 | 市面常见方案 |
|------|-----------|-------------|
| 💰 **消耗倍率** | **0.09x**（官方价的9%） | 1.0x ~ 3.0x |
| 💵 **充值比例** | **1:1**（¥1 = $1） | ¥5~¥8 = $1 |
| 🔒 **号池质量** | **100%原生官方**，无掺假 | 混合号池、共享号池 |
| ⚡ **故障切换** | **毫秒级自动切换** | 手动切换或无切换 |
| 🔌 **接口兼容** | **OpenAI原生格式** | 自定义格式，需改代码 |
| 🧪 **免费测试** | ✅ 注册即送 | ❌ 大多不提供 |
| ⏳ **额度有效期** | **永久有效，不清零** | 月度/年度清零 |

---

## ✨ 核心优势 | Core Advantages

### 💰 0.09x 极致低价 | Ultra-Low Pricing
- 仅为OpenAI官方价格的**9%**，GPT-4o百万token仅需约**$0.6**
- Only **9%** of OpenAI's official pricing. GPT-4o costs ~**$0.6** per 1M tokens.

### 💵 1:1 充值比例 | 1:1 Recharge Rate
- **充1元人民币 = 1美元官方额度**，无汇率加价
- **¥1 CNY = $1 USD** official quota. No exchange rate markup.

### 🔒 100% 原生官方号池 | 100% Native Official Pool
- 所有账号均为**原生官方注册**，无共享、无掺假、无二次中转
- All accounts are **natively registered**. No sharing, no mixing, no secondary proxying.

### ⚡ 毫秒级故障切换 | Millisecond Failover
- 多账号智能负载均衡 + 毫秒级自动故障切换，**可用率 99.9%+**
- Multi-account intelligent load balancing + ms-level auto failover. **99.9%+ uptime.**

### 🔌 OpenAI接口兼容 | OpenAI Compatible
- 完全兼容OpenAI API规范，**仅需更改Base URL，零代码迁移**
- Fully OpenAI API compatible. **Just change the Base URL. Zero code migration.**

---

## 📋 支持模型列表 | Supported Models

### 🔥 已上线 | Live Now

| 提供商 | 模型 | 状态 |
|--------|------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ |
| **Anthropic** | Claude 4 Opus, Claude 4 Sonnet, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus | ✅ |
| **Google** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ |
| **Antigravity** | Antigravity Series | ✅ |

### 🔜 即将上线 | Coming Soon

| 提供商 | 模型 | 状态 |
|--------|------|------|
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1 | 🔜 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 |
| **Meta** | Llama 3, Llama 4 | 🔜 |

> 💡 持续更新中，支持模型不断增加！ | Continuously updating with more models!

---

## 🚀 快速开始 | Quick Start

### 方式一：curl

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello from BlueEagle AI Gateway!"}
    ]
  }'
```

### 方式二：Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Hello from BlueEagle AI Gateway!"}
    ]
)

print(response.choices[0].message.content)
```

### 方式三：Node.js

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY",
  baseURL: "https://ahg.codes/v1"
});

const response = await client.chat.completions.create({
  model: "gpt-4o",
  messages: [
    { role: "user", content: "Hello from BlueEagle AI Gateway!" }
  ]
});

console.log(response.choices[0].message.content);
```

> 🎯 **就这么简单！** 只需将 `base_url` 改为 `https://ahg.codes/v1`，其余代码完全不变。
>
> 🎯 **It's that simple!** Just change `base_url` to `https://ahg.codes/v1`. Everything else stays the same.

---

## 💰 充值与计费说明 | Pricing & Billing

### 充值比例 | Recharge Rate

| 充值金额 (CNY) | 获得额度 (USD) | 等效官方价 (USD) |
|----------------|---------------|------------------|
| ¥10 | $10 | $10 |
| ¥50 | $50 | $50 |
| ¥100 | $100 | $100 |
| ¥500 | $500 | $500 |

### 消耗示例 | Usage Examples

| 模型 | 官方价格 (per 1M tokens) | 蓝鹰价格 (per 1M tokens) | 节省比例 |
|------|--------------------------|--------------------------|---------|
| GPT-4o | $5.00 | **~$0.45** | **91%** |
| GPT-4o-mini | $0.60 | **~$0.05** | **91%** |
| Claude 3.5 Sonnet | $3.00 | **~$0.27** | **91%** |
| Gemini 2.5 Pro | $2.50 | **~$0.23** | **91%** |

> 📌 按量计费，用多少付多少，**额度永久有效、不清零**
>
> 📌 Pay-as-you-go. **Balance never expires.**

---

## ⚔️ 竞品对比 | Competitive Comparison

| 特性 | 🔥 蓝鹰AI网关 | OpenRouter | One API | 其他中转站 |
|------|-------------|-----------|---------|-----------|
| **消耗倍率** | **0.09x** ✅ | 0.7x ~ 1.0x | 自定义 | 0.3x ~ 2.0x |
| **充值比例** | **1:1** ✅ | 1:1（$计价） | 自定义 | ¥5~¥8 = $1 |
| **原生号池** | **100%** ✅ | 未知 | 混合 | 大多混合 |
| **故障切换** | **毫秒级** ✅ | 有限 | 无 | 有限 |
| **OpenAI兼容** | **完全** ✅ | 部分 | 完全 | 部分 |
| **免费测试** | ✅ | ✅ | ✅ | ❌ 大多 |
| **额度有效期** | **永久** ✅ | 永久 | 永久 | 月清零 |

---

## 🔧 集成示例 | Integration Examples

### 在现有项目中快速替换 | Quick Replace in Existing Projects

**替换前 | Before:**
```python
client = OpenAI(
    api_key="sk-xxx",
    base_url="https://api.openai.com/v1"
)
```

**替换后 | After:**
```python
client = OpenAI(
    api_key="YOUR_BLUEEAGLE_KEY",
    base_url="https://ahg.codes/v1"
)
```

### 支持的框架 | Compatible Frameworks

蓝鹰AI网关兼容所有使用OpenAI API格式的框架和应用：

BlueEagle AI Gateway is compatible with all frameworks and applications that use the OpenAI API format:

- [LangChain](https://github.com/langchain-ai/langchain)
- [LlamaIndex](https://github.com/run-llama/llama_index)
- [Dify](https://github.com/langgenius/dify)
- [FastGPT](https://github.com/labring/FastGPT)
- [ChatGPT-Next-Web](https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web)
- [LobeChat](https://github.com/lobehub/lobe-chat)
- [Open WebUI](https://github.com/open-webui/open-webui)
- Cursor / Continue / Copilot 等IDE插件
- And more...

---

## 📞 联系与支持 | Contact & Support

- 🌐 **官方网站 | Official Website**: [https://ahg.codes](https://ahg.codes)
- 📧 **邮箱 | Email**: support@ahg.codes
- 💬 **TG群组 | Telegram**: [https://ahg.codes](https://ahg.codes)

> 🎁 **注册即送免费测试额度，立即体验！**
>
> 🎁 **Sign up now and get free trial credits!**

---

## ⚠️ 免责声明 | Disclaimer

本项目为蓝鹰AI网关（BlueEagle AI Gateway）的官方宣传仓库。所有服务均通过 [https://ahg.codes](https://ahg.codes) 提供。使用本服务时，请遵守当地法律法规及AI模型提供商的使用条款。

This repository is the official promotional page for BlueEagle AI Gateway. All services are provided through [https://ahg.codes](https://ahg.codes). Users must comply with local laws and the terms of service of respective AI model providers.

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个Star！⭐**

**⭐ If this project helps you, please give it a Star! ⭐**

**Powered by [BlueEagle AI Gateway](https://ahg.codes) 🦅**

</div>
