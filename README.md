# zhangyuqi科研skill

[English](README.en.md) · [下载 v1.0.0](https://github.com/yuqizhang777/zhangyuqi-research-skills/releases/download/v1.0.0/english-paper-writing-v1.0.0.zip) · [使用示例](examples/prompts.md) · [MIT 许可证](LICENSE)

面向科研写作的开放技能库。第一个技能是 **英文论文写作（English Paper Writing）**：帮助作者把观点、方法和结果写清楚，让相邻句子自然衔接，同时保留科学含义。

它是一组供 AI 助手读取的写作指令，不是模型、浏览器插件或付费润色服务。安装无需 API Key、额外模型或第三方 Python 包。

## 英文论文写作

| 项目 | 内容 |
|---|---|
| 技能显示名 | 英文论文写作 |
| 技能标识 | `english-paper-writing` |
| 适用任务 | 英文论文起草、中文转英文、英文润色、摘要与结论整理、方法说明、结果分析和审稿回复 |
| 核心原则 | 观点先行；主语和动作明确；适当使用短句与主动语态；句间有逻辑；每段有主线 |
| 保留内容 | 专业术语、数据、单位、公式、引用及实验条件 |
| 推荐客户端 | 支持本地 Skills 的 Codex；其他助手可手动读取 `SKILL.md`，具体集成方式依客户端而定 |

### 它具体改善什么

- **句子：**拆开同时塞入条件、操作、数字和结论的长句，保留必要解释。
- **句间：**检查后一句如何接住前一句，修正突然跳题、代词不清和虚假的因果连接。
- **段落：**让方法按操作顺序展开，让结果先说明发现，再给证据。
- **全文：**区分摘要、引言、结果、讨论、结论和图注的任务，减少重复。
- **改写核对：**不仅核对数字，还核对对象、年份、样本范围、比较方向与因果含义。

短句不是越短越好，主动语态也不是全部改成“We”。原文已经清楚时保留原文；研究中的真实不确定性用准确措辞表达。

## 下载与安装

### 方法一：ZIP 手动安装，无需命令行

1. 下载上方的 **v1.0.0 ZIP**，或进入仓库页面，选择 **Code → Download ZIP** 获取当前主分支。
2. 解压，找到 `skills/english-paper-writing` 文件夹。
3. 将整个文件夹复制到 Codex 的用户技能目录，最终路径应为：

```text
Windows: C:\Users\你的用户名\.agents\skills\english-paper-writing\SKILL.md
macOS/Linux: ~/.agents/skills/english-paper-writing/SKILL.md
```

项目内安装也可以放在该项目的 `.agents/skills/english-paper-writing`。不要把整个仓库误放成技能目录，也不要只复制 `SKILL.md` 而漏掉 `references`。

Codex 的加载目录以[官方文档](https://developers.openai.com/codex/skills/)为准。如果当前客户端使用其他已配置的技能目录，请安装到该目录；不要同时在多个加载目录重复安装。安装后查看技能列表，未出现时重启客户端。

### 方法二：Git 下载并安装

需要 Git 和 Python 3.9 或以上版本。执行：

```bash
git clone https://github.com/yuqizhang777/zhangyuqi-research-skills.git
cd zhangyuqi-research-skills
python scripts/install.py
```

Windows 上也可以使用 `py scripts/install.py`；macOS/Linux 可使用 `python3 scripts/install.py`。默认安装到 `~/.agents/skills/english-paper-writing`。

如果需要指定技能目录，例如当前客户端加载 `D:\MySkills`：

```powershell
python scripts/install.py --target "D:\MySkills"
```

`--target` 是技能目录的父目录。仅把文件放到 D 盘不会自动修改客户端的扫描设置；请使用客户端已加载的目录，或按客户端支持的方式建立链接。

安装脚本只复制本仓库的技能文件，不联网、不修改客户端配置。同名技能已存在时默认停止。确认更新后可使用：

```bash
git pull --ff-only
python scripts/install.py --replace
```

`--replace` 会先将旧版本保存到技能目录旁的 `skill-backups` 文件夹，校验新副本后再安装。遇到符号链接或目录联接时会停止，避免误替换链接背后的文件。

## 如何调用

在支持 `$技能名` 的 Codex 界面中输入：

```text
请使用 $english-paper-writing 修改以下段落。
先讲清主要意思，再检查每句话和相邻句之间的逻辑。
保留专业含义、数值和引用，不要过度压缩。

[粘贴原文]
```

英文调用示例：

```text
Use $english-paper-writing to revise the paragraph below.
Make the main point clear, connect adjacent sentences, and preserve
the technical meaning, numbers, citations, and experimental conditions.

[Paste your paragraph]
```

也可以直接要求助手读取 `skills/english-paper-writing/SKILL.md` 并按其规范写作。无需在论文中逐句标注 skill，更不应把它当作研究证据引用。该技能允许客户端根据任务自动选择；需要明确使用时请显式调用。

## 简单效果示例

**修改前：**

> In order to examine whether the later observations were useful, the model parameters were kept fixed, and the later observations were masked, after which the prediction errors obtained with the original and masked inputs were compared.

**修改后：**

> We tested whether observations collected later in the season improved prediction. We kept the model parameters fixed and masked those observations. We then compared prediction errors for the original and masked inputs.

改写依次说明目的、操作和比较，保留“固定模型后遮蔽输入”的含义。其他方法段、结果段和段落衔接示例见[示例文件](skills/english-paper-writing/references/examples.md)。示例中的方法和数字仅用于演示表达，不是实证结果。

## 文件结构

```text
skills/english-paper-writing/
  SKILL.md                      核心写作规范
  agents/openai.yaml             名称、调用提示和自动选择设置
  references/examples.md         改写前后示例与句间逻辑说明
  references/section-guide.md    各章节的表达重点
  references/sources.md          设计来源与参考资料
examples/prompts.md              可复制的调用模板
scripts/install.py              跨平台本地安装脚本
```

## 使用建议

- 一次提供一个完整段落或小节，必要时附上前后文。
- 说明任务是忠实润色、翻译还是结构改写；标出不可修改的数字、术语和句子。
- 写摘要时提供目标期刊当前字数要求；请勿把某个期刊的要求当作所有论文的标准。
- 优先检查“读者是否能直接理解”，不要把字数更少当成唯一目标。

文字优化不能代替事实核验、文献阅读或研究设计。作者负责最终内容，并按所在机构和目标期刊的要求说明 AI 工具使用情况。

## 反馈、版本与许可

欢迎通过 [Issues](https://github.com/yuqizhang777/zhangyuqi-research-skills/issues) 提交匿名化的改写示例、安装问题或建议。请勿提交未获授权公开的稿件、审稿信或个人信息。

首个公开版本为 **v1.0.0**。代码和原创说明按 MIT 许可证发布；外部资料保留各自许可证。本库整理自科研写作实践和导师反馈，并选择性参考公开写作工作流，见[来源说明](skills/english-paper-writing/references/sources.md)。
