# YOWAYOW

[下载 ChatGPT 插件 ZIP · Download](https://github.com/sylvia92yow-arch/yowayow-heart-decision/raw/refs/heads/main/yowayow.zip)

## ChatGPT 网页版

1. 下载上方的 `yowayow.zip`，保持压缩。GitHub 的 Code → Download ZIP 会下载整个仓库，不能直接导入。
2. 打开「插件 → 添加 ZIP 文件」，选中插件包，按提示确认连接。
3. 新建对话，输入 @ 选择 YOWAYOW，然后试试这句话。

> 这次申请能通过吗？请打开六爻铜钱摇卦界面，我要自己摇六次。

如果没有 ZIP 入口，可在「插件 → ＋ → 添加自定义 MCP 服务器」中填写名称 YOWAYOW，身份验证选 **无（None）**，服务器 URL 复制下方这一行。两种方式选一种即可。若两个入口都不可用，请检查账号或工作区权限。

```text
https://mcp.yowayow.com/mcp
```

## ChatGPT web

Download the plugin ZIP above. In Plugins, choose Add ZIP file and confirm the connection. Alternatively, add the custom MCP server above with authentication set to None. Availability depends on your account and workspace. Select @YOWAYOW and ask “Will my application be approved? Open the coin toss so I can cast six times myself.”

## Codex CLI

在支持插件的 Codex 终端中运行，安装后新开会话。Run in a terminal with a plugin-enabled Codex CLI, then start a new session.

```sh
codex plugin marketplace add sylvia92yow-arch/yowayow-heart-decision && codex plugin add yowayow@yowayow-community
```

铜钱互动需要客户端支持 MCP Apps。问题和排盘输入会发给 YOWAYOW，保存报告需另行确认。Interactive casting requires MCP Apps. Questions and casting inputs go to YOWAYOW. Saving a report requires separate confirmation. [Privacy](https://mcp.yowayow.com/privacy/)

原心卦独立技能仍可单独使用。 [Original Mind-Key skill](SKILL.md) · [中文](SKILL.zh-CN.md)
