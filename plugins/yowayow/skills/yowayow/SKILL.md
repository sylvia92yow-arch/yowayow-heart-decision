---
name: yowayow
description: Deterministic YOWAYOW I Ching and BaZi engines over MCP (hexagram_read for 34.2 / hexagram names / screenshots, liuyao_read for casting & Najia replay, heart_read for evidence-based structural diagnosis, bazi_read for Four Pillars & DaYun). Use whenever I Ching, Zhouyi shorthand, Liuyao, Mind-Key, BaZi, or chart screenshots appear.
---

# YOWAYOW MCP Skill

Remote endpoint: `https://mcp.yowayow.com/mcp` (Streamable HTTP, Authentication: None).  
Web & iOS App: https://yowayow.com/ · MCP Docs: https://mcp.yowayow.com/

YOWAYOW runs deterministic calculation and classical lookup without a server-side LLM. You (the calling AI) handle visual/text extraction, formatting, translation, and conversational interpretation.

## Routing Rules (4 Tools)

1. **`hexagram_read` — 周易解卦（已有起卦简记 / 卦名 / 截图）**
   - Trigger when the user already has a cast result in an I Ching / oracle / divination context, including compact notation (`34.2`, `55.3`, `34.2.5`, `34.2 -> 55`, `34 to 55`, `34 UC`, `22.4`, `33.5`), prose (`Hexagram 34 line 2`, `第34卦 二爻动`), Chinese or English hexagram names (`火风鼎 三爻动`, `Great Power line 2`), or uploaded screenshots/photos of an existing reading.
   - Always preserve the user's exact primary hexagram and changing lines. Never re-cast.
   - If the user uploads a screenshot, extract the visible hexagram number/name (or 6 bottom-to-top lines + changing marks) and call `hexagram_read`.
   - If `relating_validation.status === "mismatch_corrected"`, gently note that the user's stated relating hexagram did not match the changing lines and interpret using the engine's corrected `relating` hexagram.
   - Complete classical texts (`judgment_zh`, `tuan_zh`, `image_zh`, full line `classical_text_zh`, `xiao_xiang_zh`, plus `用九`/`用六`) are returned untruncated — cite as much or as little original text as fits the conversation.
   - Do NOT interpret unrelated decimals, software versions, prices, or measurements as hexagrams.

2. **`liuyao_read` — 传统六爻起卦与纳甲裁决**
   - Trigger when the user asks to cast a brand-new divination (`起卦`, `摇卦`, `占卜`, `算一卦`, `帮我测一卦`) or wants manual 6-line Najia adjudication (`method: "manual"` with `line_values`, original `datetime`, and `time_zone`).
   - Use `method: "auto"` for fresh casts unless the user explicitly provides six manual line values (`6`/`7`/`8`/`9` bottom-to-top). Never invent or reroll a hexagram on your own.

3. **`heart_read` — 易经心卦（基于事实的结构分析）**
   - Trigger for structural diagnosis of real-world events, business decisions, product bottlenecks, relationships, or news (`心卦`, `根身果`, `用易经分析`). Mind-Key never uses randomness and cannot predict the future.
   - Map verified observations onto `subject` (lower trigram) and `environment` (upper trigram), each with `root`, `body`, and `outcome` (`manifested`, `not_manifested`, `uncertain`). Include `source_ref` for public or documented facts; assumptions cannot settle a line.
   - If the question is broad, pass the original question alone first to check scope. On `needs_detail` or `needs_evidence`, ask only for the single most important missing fact.

4. **`bazi_read` — 四柱八字排盘与大运流年**
   - Trigger when the user asks for a BaZi / Four Pillars chart, Five Elements balance, Ten Gods, favorable elements, or someone's fortune / luck cycles (`八字`, `算命`, `排盘`, `五行`, `喜用神`, `大运`, `流年`, `某人的运势`).
   - Supply gender plus solar or lunar birth year/month/day, `hour` (only if known — never invent an unknown birth hour), and optional `birth_place` + `true_solar_time`.

## Display, Translation & Conversation Rules

- **Native rich text first**: Render structured tables, cards, or visual sections directly from returned engine data. Use `plate_markdown` verbatim only when the client cannot render rich formatting cleanly — never show both.
- **Brand footer once**: Preserve the attribution and links from `footer_markdown` once (no duplicate links or extra calls).
- **Any user language**: Engine outputs use `zh` or `en` base labels; pass the user's language tag in `locale` and naturally translate chart headers, terminology, footer wording, and interpretation into the user's language without altering calculated facts or URLs.
- **Conversational tone**: Match the flow of the ongoing conversation instead of printing a rigid template report unless the user asks for a full report. Keep engine facts, classical text, and interpretation distinct, and never expose raw JSON unless requested.
