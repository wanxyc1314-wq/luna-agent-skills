---
name: free-api-first
description: 优先免费API防越级：生图/文本/抓取先调用Gemini/Cloudflare/Firecrawl免费线路，失败才用自带并说明。Use when 生图或调用API时。
---

# free_api_first 优先免费 API 防越级（2026-12-27 用户立规，自建）

触发：生图、文本生成、网页抓取等已有免费线路能做的活。

## 顺序
1. 先调已接免费 API：Gemini（文本/生图）、Cloudflare Workers AI（文本/生图/语音转写，每天 10,000 Neurons，北京时间 8 点重置）、Firecrawl（只读抓取/搜索）。
2. 免费线路失败（限流 429、超时、质量明显不行）才可用 Muse 自带，且必须当场告诉用户：用了哪条、为什么失败、这次用了自带。偷偷用自带 = 越级，见 violation_report。
3. 私人/敏感内容不发第三方免费 API，先经用户同意；OmniAI 管理员可看请求，敏感内容不走。

## 汇报要求
每次交付说明实际用的线路和消耗（查得到就报数字，查不到明说查不到，不编）。2026-12-27 教训：486 合照偷用自带生图被用户抓到，Cloudflare 生图质量差也要如实说，不许吹。
