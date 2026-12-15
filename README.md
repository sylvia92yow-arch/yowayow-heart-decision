# YOWAYOW · 易经实用主义

[下载插件 ZIP · Download plugin](https://github.com/sylvia92yow-arch/yowayow-heart-decision/raw/refs/heads/main/yowayow.zip)　[中文官网](https://yowayow.com/zh/)　[Website](https://yowayow.com/)　[App Store](https://apps.apple.com/app/id6776067068)

<p>
  <img src="docs/liuyao.png" width="30%" align="top" alt="六爻摇卦 · Coin casting">
  <img src="docs/heart-zh.png" width="30%" align="top" alt="心卦六位事实">
  <img src="docs/heart-en.png" width="30%" align="top" alt="Interactive Mind-Key reading">
</p>

## 中文

**六爻占问**　想问一件事会怎样发展，可以亲手摇六次铜钱，也可以自动起卦或输入已有的六爻。展开卡片查看排盘和卦理依据。

**心卦分析**　心卦不能占卜。它用《易经》的结构拆解已发生的事，从个人经历到新闻事件，都可以从中寻找解决问题的启发。点选上下卦中的根、身、果，就能看到每一爻对应的事实。

### 安装

1. 下载上方的 yowayow.zip，保持压缩。请勿使用 GitHub 的 Code → Download ZIP，那个文件包含整个仓库。
2. 在 ChatGPT 网页版选择「插件 → 添加 ZIP 文件」，按提示确认连接。若只有自定义 MCP 入口，直接添加下方地址，名称填 YOWAYOW，身份验证选 **无**。两种方式选一种即可，入口取决于账号和工作区权限。
3. 新建对话，选中 @YOWAYOW。旧版用户请更新插件或刷新工具列表。

```text
https://mcp.yowayow.com/mcp
```

> 请打开铜钱摇卦，我想自己摇六次。这次申请能通过吗？

> 我们已经做完内测，但合作方还没安排验收。用心卦帮我看看，交付到底卡在哪？

在支持 MCP Apps 的客户端，点「保存报告」可前往官网预览。登录或注册并确认后才会存入个人报告。预览链接包含报告内容，请勿转发。[隐私政策](https://mcp.yowayow.com/zh/privacy/)

## English

**Liuyao** offers traditional divination. Toss three coins six times, cast automatically or replay a previous chart. Open the card to review the lines and supporting evidence.

**Mind-Key** analyzes events that have already happened, from personal experiences to public news. It cannot predict the future. Select a line to see the observation behind the root, body or result of each side.

### Installation

Download yowayow.zip above. In ChatGPT on the web, open Plugins → Add ZIP file and confirm the connection. Alternatively, add the MCP URL above with authentication set to **None**. Availability depends on your account and workspace. Refresh tools after upgrading. Select @YOWAYOW in a new chat.

> Will my application be approved? Open the coin toss so I can cast six times myself.

> Testing is complete, but our partner has yet to schedule acceptance. Use Mind-Key to explore the delay.

Interactive cards require MCP Apps support. Choose **Save report** to preview on YOWAYOW. Sign in or register and confirm to save privately. The preview URL contains report data. Keep it private. [Privacy](https://mcp.yowayow.com/privacy/)

### Codex CLI

终端安装后新建会话。Run in a terminal with a plugin-enabled CLI and start a new session.

```sh
codex plugin marketplace add sylvia92yow-arch/yowayow-heart-decision && codex plugin add yowayow@yowayow-community
```

[统一技能 · Unified skill](plugins/yowayow/skills/yowayow/SKILL.md) · [MIT](LICENSE)
