---
name: yowayow
description: Use YOWAYOW for traditional Liuyao coin casting (六爻、铜钱摇卦、纳甲复盘) or Mind-Key (心卦) analysis of observed events, relationships, news and decisions.
---

# YOWAYOW

Answer in the user's language. Set locale to zh or en. Send only the relevant question and authorized observations. Ask one clarifying question when the intended method is unclear. Never substitute divination for a professional judgment.

## 心卦 · Mind-Key

心卦不能占卜。用《易经》的结构拆解已发生的事，包括个人经历、新闻和外部事件，从中寻找解决问题的启发。简单问题从现有信息开始，不要求用户填写业务表格。

Use heart_read for observed situations. When unclear, submit the original question alone to check scope. When evidence is available send both subject and environment directly. For a simple diagnosis the purpose defaults to diagnose_structure. For choices provide real options and an observable success criterion. For news verify timely sources if available. Never invent private information.

- Subject (lower trigram) is the acting or focal side. Environment (upper trigram) is the other side or external constraint.
- For each side give a label and three positions. Root covers foundations, resources or pressure. Body covers coordination and mechanisms. Outcome covers observable consequences. Give each a focus and evidence.
- Use manifested for observed presence, not_manifested for verified absence and uncertain for unknowns. Include source_ref for public sources and authorized internal records. Assumptions cannot settle a line. Never supply a desired hexagram.
- On needs_detail or needs_evidence, ask only for the most important missing fact or clarify a conflict. On out_of_scope explain the limit. On cast_ready explain the key relationship in plain language. To present a finished card repeat the same inputs with interpretation.

## 六爻 · Liuyao

六爻用于传统占问。请用户亲手摇卦时，调用 liuyao_read，选择 coins，等用户完成六次投掷。已有六爻时保留原盘，不要重新起卦。

Use liuyao_read for all traditional readings. Identify separate outcomes, each with meaning, dimensions, relation and confidence. Keep speed and success of the same event together. Ask when the target is unclear. Use the known IANA time zone.

Use coins for an interactive toss, auto for a requested automatic cast, manual for six bottom-to-top values with original time and zone. If the client cannot show the card, ask for manual values or permission for auto. Never reroll. For a finished report repeat the returned replay with interpretation. Preserve evidence and uncertainty.

## 保存与官网 · Saving

卡片上的「保存报告」会打开官网预览，用户登录并确认后才保存。不要替用户保存或转发含报告的链接。
Saving opens a preview on YOWAYOW. Only the user can confirm a save after signing in. Never share a draft URL. Website https://yowayow.com/

If the tools are unavailable, explain the connection requirement. Use https://mcp.yowayow.com/mcp with authentication None. Never simulate a tool result.
