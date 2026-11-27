# Suno Song Workshop · 零基础 AI 音乐创作向导

**不会乐理、不懂 AI、没写过提示词，也能做出自己的第一首歌。**

这是一个面向新手的 [Agent Skill](https://agentskills.io/)，让 AI 助手一步一步带你使用 [Suno](https://suno.com/create)：选主题、写歌词、定风格、生成、修改、下载或分享。

[English](README_EN.md) · [在线试用小工具](https://wanggaoxingnb-cyber.github.io/suno-song-workshop/playground/) · [打开 Skill](SKILL.md) · [报告问题](https://github.com/wanggaoxingnb-cyber/suno-song-workshop/issues)

## 适合谁

- 想给朋友做生日歌，但不知道从哪里开始；
- 已经写好一段文字，想变成中文流行、民谣或说唱；
- 只想生成阅读、旅行或运动时的纯音乐；
- 用过 Suno，但不知道怎样修改歌词、声音和听不清的问题；
- 想让自己的 AI 助手拥有一套可重复的带做流程。

**不需要会编程，不需要先懂“模型”是什么，也不需要提供真实故事。**

## 不懂 GitHub？从这里开始

### 方法一：直接用免安装小工具

**[在线打开小工具](https://wanggaoxingnb-cyber.github.io/suno-song-workshop/playground/)**：选择主题和风格，复制生成的文字到 [Suno](https://suno.com/create)。

也可以下载仓库中的 [`playground/index.html`](playground/index.html)，用浏览器离线打开。

这个小工具只帮你组织歌曲描述、作词请求和风格提示，**不会生成音频**，不需要 API Key，不联网，也不收集输入。

### 方法二：复制给 AI 助手

打开 [`SKILL.md`](SKILL.md)，把内容交给你的 AI 助手，然后说：

> 请按照这份向导，一步一步带我用 Suno 做一首歌。我完全没用过，想做一首送给朋友的生日歌。

首次使用后，可以按该助手的 Skills 文档安装，获得自动触发能力。

### 方法三：安装为 Claude Code 个人 Skill

在终端逐条运行以下命令。它们会从本公开仓库下载文件；执行前可先阅读源码。

```bash
git clone https://github.com/wanggaoxingnb-cyber/suno-song-workshop.git
```

```bash
mkdir -p ~/.claude/skills && cp -R suno-song-workshop ~/.claude/skills/
```

然后重新打开 Claude Code，输入：

```text
/suno-song-workshop
```

也可以说：

> 用 suno-song-workshop，带我把这段歌词做成一首温暖的中文流行歌。

Claude Code 个人 Skill 的官方位置是 `~/.claude/skills/<skill-name>/SKILL.md`。其他支持 Agent Skills 的客户端，请按其安装文档放置完整目录；不同客户端的自动发现方式可能不同。

## 你会学到什么

```text
想做什么 → 选模式 → 填内容 → 点创建 → 听与修改 → 下载或分享
```

1. **说清想法**：生日祝福、旅行、毕业、失恋，或一种说不出的情绪。
2. **选最简单的路径**：简单模式快速体验；自定义模式控制歌词与风格。
3. **准备内容**：自己写词、让 AI 帮写，或选择纯音乐。
4. **描述风格**：语言＋人声＋流派＋情绪＋快慢＋乐器。
5. **生成与修改**：选喜欢的版本，针对歌词、速度、声音或伴奏继续调整。
6. **下载或分享**：复制链接或按当前账号权限导出。

## 直接试试这些指令

```text
用 suno-song-workshop，一步一步带我做一首温暖的中文生日歌。
```

```text
用 suno-song-workshop，生成适合夜间阅读的放松纯音乐。
```

```text
我的中文说唱总是听不清，帮我减少字数、调整停顿和伴奏。
```

## 仓库结构

```text
suno-song-workshop/
├── SKILL.md                     # Agent 读取的完整创作流程
├── README_EN.md                 # English guide
├── playground/index.html        # 无依赖、无网络的提示词小工具
├── references/
│   ├── lyric-craft.md           # 可选歌词结构与修改指南
│   ├── suno-workflow.md         # 界面、风格示例与常见问题
│   └── sharing-rights.md        # 下载、分享、商用与发行核查
├── templates/                   # 可选创作卡与版本记录
└── scripts/check-skill.py       # 离线结构检查，标准库，无安装依赖
```

## 这不是什么

- 不是 Suno 官方产品、插件或 API 集成；
- 不替你登录、充值、发布、上传或开启变现；
- 不保证每次生成都得到特定声音或满意结果；
- 不把“安装成功”当成“已生成好听的歌曲”。

Suno 的界面、额度和使用规则会变化。公开分享、商用和正式发行前，请核对[当前官方规则](references/sharing-rights.md)。免费试听、公开上传、商业使用与版权保护不是同一件事。

## 验证状态

- 已验证：Skill 文件结构、相对引用、Claude Code 与 Codex 本机发现入口、分享包独立解压。
- 适用格式：Agent Skills 标准；其他客户端请按各自文档安装，不宣称完全兼容。
- 音乐结果：每次生成可能不同，由使用者实际试听决定。

## 反馈与 Star

如果你试用了，欢迎在 [Issues](https://github.com/wanggaoxingnb-cyber/suno-song-workshop/issues) 留下：使用场景、客户端、卡住的步骤，或希望增加的风格示例。请不要上传密码、验证码、私人账号截图或他人的歌词。

如果它帮你完成了第一首歌，欢迎点亮 **Star**，让更多人发现这个小工具。也欢迎提交改进，见 [CONTRIBUTING.md](CONTRIBUTING.md)。

作者：王高兴 · License: [MIT](LICENSE)
