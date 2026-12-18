# <img src="docs/icon.png" width="28" height="28" align="absmiddle" alt="YOWAYOW"> YOWAYOW MCP & Skill
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-sylvia92yow-arch-yowayow-heart-decision-4c9ccc4a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-sylvia92yow-arch-yowayow-heart-decision-4c9ccc4a)


Deterministic I Ching (`34.2`), Liuyao, Mind-Key, and Four-Pillar BaZi calculation engines over remote MCP — no login, no API key, no server-side LLM.

[中文官网 · yowayow.com/zh/](https://yowayow.com/zh/) · [Website · yowayow.com](https://yowayow.com/) · [MCP 文档 · Docs](https://mcp.yowayow.com/zh/) · [English Docs](https://mcp.yowayow.com/) · [插件下载 · yowayow.zip](https://github.com/sylvia92yow-arch/yowayow-heart-decision/raw/refs/heads/main/yowayow.zip) · [iOS App](https://apps.apple.com/app/id6776067068) · [开源引擎 · yowayow-open](https://github.com/sylvia92yow-arch/yowayow-open)

```text
https://mcp.yowayow.com/mcp
```

> Streamable HTTP · 无需鉴权（Auth: None）· 零服务端大模型 · 支持任意语言自动翻译

---

## 四个确定性工具 · Four Tools

| 工具 / Tool | 用途 / Purpose | 典型触发示例 / Example Prompts |
| :--- | :--- | :--- |
| `hexagram_read` | **周易解卦**：直接识别 `34.2`、`55.3`、`34 UC`、`火风鼎 三爻动`、`Great Power line 2` 或卦图截图；返回完整《周易》卦辞、彖传、大象、384 爻原文与小象，并自动校验变卦是否正确（`34.5 -> 10` 会纠偏为第 43 卦）。严禁重新起卦。 | `刚摇到 34.5，帮我解一下` / `I got 34.2, what does it mean?` |
| `liuyao_read` | **传统六爻**：复用 App 同源纳甲排盘引擎，支持自动起卦或手动六爻（`6/7/8/9`）按原占时复盘，完整给出世应、用神、六亲、六神、月建日辰、动变与应期依据。 | `帮我起一卦，看看未来半年这个新计划顺不顺利` |
| `heart_read` | **易经心卦**：基于已核实事实（非随机占卜）把主体与环境的「根 · 身 · 果」映射至六爻，拆解商业、产品、协作或处境困局。 | `结合团队与客户反馈事实，用心卦分析项目为什么慢下来了` |
| `bazi_read` | **四柱八字**：支持公历/农历、城市真太阳时与未知时辰，精准计算四柱、十神、藏干、十二长生、空亡纳音神煞、合冲与大运流年。 | `1990年1月1日早8点北京出生，男，排个八字看看今年和当前大运` |

---

## 各客户端接入指南 · Connect Your AI Client

### ChatGPT（网页 / 桌面端）
1. 在 ChatGPT 打开 **Settings / 设置 → Apps & Connectors**（需在对应界面开启开发者模式 / 创建连接器）。
2. 新建自定义 MCP 连接器，名称填 **YOWAYOW**，MCP Server URL 填写 `https://mcp.yowayow.com/mcp`，Authentication 选 **None / 无** 后保存。
3. 若工作区仅开放插件 ZIP 上传入口，可下载上方 [yowayow.zip](https://github.com/sylvia92yow-arch/yowayow-heart-decision/raw/refs/heads/main/yowayow.zip) 直接导入（保持压缩包状态，请勿使用 GitHub 的 Download ZIP）。

### Claude（网页 / 桌面端 & Claude Code）
- **Claude 网页 / 桌面端**：进入 **Settings → Connectors → Add custom connector**，填入 `https://mcp.yowayow.com/mcp`，无需认证即可开启。
- **Claude Code**：
  ```sh
  claude mcp add --transport http yowayow https://mcp.yowayow.com/mcp
  ```

### 豆包 · Doubao
1. 打开豆包设置中的 **MCP / 插件管理**，选择添加自定义 MCP 服务。
2. 传输类型选择 **Streamable HTTP**，填入 `https://mcp.yowayow.com/mcp`，鉴权选 **无（None）** 并保存启用。

### WorkBuddy
1. 在 WorkBuddy 的 **工具 / MCP 设置** 中选择新建远程 MCP。
2. 服务地址填入 `https://mcp.yowayow.com/mcp`（无需配置环境变量或密钥），保存后即可在对话中自动触发。

### DeepSeek（Harness / `dsh`）
在 `~/.dsh/cordis.patch.yml` 中加入以下配置后重启会话：

```yaml
- insert:
  - id: mcp-yowayow
    name: '@deepseek-ai/dsh-mcp-client'
    config:
      serverName: 'yowayow'
      transport: streamable-http
      url: 'https://mcp.yowayow.com/mcp'
```

### Cursor / Windsurf / 通用 MCP JSON
在客户端的 MCP 配置文件（如 `.cursor/mcp.json`）中加入：

```json
{
  "mcpServers": {
    "yowayow": {
      "url": "https://mcp.yowayow.com/mcp"
    }
  }
}
```

### Codex CLI（MCP 与 Skill 插件）
直接添加远程 MCP，或通过 Codex 插件市场安装统一 Skill 与 MCP 配置：

```sh
# 方式一：仅添加远程 MCP
codex mcp add yowayow --url https://mcp.yowayow.com/mcp

# 方式二：安装含统一 Skill 的官方插件包
codex plugin marketplace add sylvia92yow-arch/yowayow-heart-decision && codex plugin add yowayow@yowayow-community
```

---

## 关于内置 Skill · Unified Agent Skill

仓库内置 [plugins/yowayow/skills/yowayow/SKILL.md](plugins/yowayow/skills/yowayow/SKILL.md)（并随 [package.py](package.py) 同步打包进 `yowayow.zip`），用于在 Codex、Claude Code、Cursor 等支持 Skill 的客户端中：
- 精准区分 `hexagram_read`（已有 `34.2` 简记 / 截图解卦）、`liuyao_read`（全新起卦 / 纳甲复盘）、`heart_read`（基于事实的结构拆解）与 `bazi_read`（四柱八字与大运）；
- 约束 AI 优先使用原生富文本排版、完整尊重引擎计算结果与原典全文、严禁擅自重摇或重复排盘，并按用户语言自动翻译。

## YOWAYOW 网页版与 App · Web & App

- 中文官网：[https://yowayow.com/zh/](https://yowayow.com/zh/)
- English Website：[https://yowayow.com/](https://yowayow.com/)
- iOS App 介绍与下载：[https://yowayow.com/zh/download/](https://yowayow.com/zh/download/) · [App Store](https://apps.apple.com/app/id6776067068)
- MCP 在线测试与文档：[https://mcp.yowayow.com/zh/](https://mcp.yowayow.com/zh/) · [https://mcp.yowayow.com/](https://mcp.yowayow.com/)
- 开发者开源引擎（6000 年天文历法 / 八字 / 六爻规则引擎）：[yowayow-open](https://github.com/sylvia92yow-arch/yowayow-open)

## 隐私与边界 · Privacy & Boundaries

- 无需账号、不收集个人问题正文或出生信息；服务端仅统计匿名的工具调用计数。
- 所有输出仅供结构化推演与古典文本参考，不替代医疗、法律、安全或重大财务决策。
- [隐私政策 · Privacy](https://mcp.yowayow.com/zh/privacy/) · [服务条款 · Terms](https://mcp.yowayow.com/zh/terms/) · [License: MIT](LICENSE)
