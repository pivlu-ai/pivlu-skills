[English](README.md) | [简体中文](README.zh-CN.md)

# Pivlu 开源技能包

![Pivlu 数据规模、三步接入和原创网站及手机样张](assets/hero-zh.png)

Pivlu 为独立开发者和小团队提供一套开源技能，覆盖 App Store 选品、原创 UI 设计和上架预检。全站与基础 MCP 免费使用，支持[免登录试查](#2-连接-pivlu-mcp)。[Pivlu 接入页](https://pivlu.com/start/)

## 三步装好

### 1. 一句话安装技能

```sh
npx skills add pivlu-ai/pivlu-skills
```

使用符合 [Skills CLI](https://github.com/vercel-labs/skills) 要求的 Node.js 版本，按提示选择自己的 AI 客户端。想将完整画廊和命令行工具保存到本地，可以克隆仓库。

```sh
git clone https://github.com/pivlu-ai/pivlu-skills.git
cd pivlu-skills
npx skills add .
```

也可以在客户端技能目录中运行以下命令，手动安装一个文件。完整安装会同时带上参考文档。

```sh
mkdir -p pivlu
curl -fsSL https://raw.githubusercontent.com/pivlu-ai/pivlu-skills/main/skills/pivlu/SKILL.md -o pivlu/SKILL.md
```

### 2. 连接 Pivlu MCP

将 `https://pivlu.com/mcp` 添加为远程 Streamable HTTP MCP 服务，按客户端提示完成免费 OAuth 授权。配置位置和排错办法见[客户端接入指南](skills/pivlu/references/clients.md)。

免登录查询使用下面的只读 POST。每 IP 每个 UTC 自然日可试查 3 次，每次最多 10 行。[参数与响应说明](skills/pivlu/references/market.md#trial-without-sign-in--免登录试查)

```sh
curl -fsS https://pivlu.com/mcp/trial/call \
  -H 'Content-Type: application/json' \
  -d '{"tool":"list_early_apps","args":{"max_days":30,"small_team":true,"limit":3,"lang":"zh"}}'
```

| AI 工具 | 快速配置 | 文件 |
| --- | --- | --- |
| Claude Code | 运行 `bash configs/claude-code.sh`，再打开 `/mcp`。 | [Shell 脚本](configs/claude-code.sh) |
| Claude Desktop | Customize → Connectors → Add custom connector，粘贴服务 URL。 | [本地桥接备选](configs/claude-desktop.json) |
| Cursor | 添加 `.cursor/mcp.json`，在 MCP 设置中点 Connect。 | [JSON](configs/cursor-mcp.json) |
| OpenAI Codex CLI | 运行 `codex mcp add pivlu --url https://pivlu.com/mcp`，再运行 `codex mcp login pivlu`。 | [TOML](configs/codex-config.toml) |
| Gemini CLI | 运行 `gemini mcp add --transport http pivlu https://pivlu.com/mcp`，再运行 `/mcp auth pivlu`。 | [JSON](configs/gemini-cli-settings.json) |
| TRAE | Settings → MCP → Add manually → Raw JSON。 | [JSON](configs/trae-mcp.json) |
| Kimi Code CLI | 合并配置，在交互界面运行 `/mcp-config login pivlu`。 | [配置步骤](configs/kimi-mcp.md) |
| Windsurf | 打开 Cascade MCP 配置，合并后刷新。 | [JSON](configs/windsurf-mcp.json) |
| Cline | MCP Servers → Configure MCP Servers，完成 OAuth。 | [JSON](configs/cline-mcp.json) |
| VS Code Copilot | Chat: Open Customizations → MCP Servers → Add Server，选择 HTTP，再选 Global → Copilot Global。 | [编辑器托管 JSON](configs/vscode-mcp.json) |

### 3. 直接提问

1. **小团队选品** “列出 5 款过去 90 天上架且被 Pivlu 标为小团队的应用。给出上架日期、赛道、商店信号、可用的月收入估算与置信度，每款补一个验证动作。”
2. **差评找痛点** “取美国商店三款记账应用的一星与两星样本，按用户任务失败的环节归类。给出样本量、评论日期和两个可复现的假设，区分样本数和评论总数。”
3. **内购定价** “比较笔记应用在美国和日本商店的公开内购，保留金额、原币种、商店地区和采集日期。没写续费周期就标未知。”
4. **原创风格应用** “为安静的阅读计时器，在 Pivlu 中挑 3 套风格并比较色板和层级。选定一套后按 DESIGN.md 输出网站和手机四屏方案，涵盖深色与辅助功能。”
5. **榜单机会** “用同日快照和同一榜单类型比较美区与日区效率类应用。给出排名、商店地区、日期、覆盖差异和开工前能验证的判断。”

## 能问什么

可从赛道和榜单缩小候选范围，再查上架日期、收入估计与可用趋势。用差评样本发现待验证的任务障碍，参考公开内购时对齐商店地区和商品类型。产品方向明确后，可用 `DESIGN.md` 推进界面方案。

### 示例 1 · 小团队早鸟选品

**问** “从过去 90 天的小团队新应用里找一款适合验证的创作工具，说明怎么筛选。”

**答** 在 **2026-11-30** 的早鸟快照中，**Chromagraph Camera** 的字段为 `release_date=2026-10-20`、`days=41`、`small_team=true`、`team_status=small`、`grade=copyable`。可用原型请目标摄影用户完成一次图片调整，观察操作卡点。`small_team` 和 `grade` 是 Pivlu 的研究标记。若工具给出 `est_month_usd`，同时保留区间与 `confidence`，注明是以 USD 表示的 App Store 月收入估算。[早鸟来源](https://pivlu.com/early/ios_6803329435/)

### 示例 2 · 竞品低星评论挖掘

**问** “用竞品的两星及以下反馈，给流媒体 App 一个优先验证的痛点。”

**答** **Disney+** 的聚合记录于 **2026-11-30 UTC** 更新，`total_reviews=1753`、`low_reviews=1147`（一星或两星）。其中公开摘录的 2 条低星样本均来自美区。粗略关键词归类发现 1 条涉及播放。先在测试环境复现网络中断后的续播，再扩大有日期记录的样本量以估计发生频次。地区字段只描述摘录样本，聚合评论数的口径为 Pivlu 观测范围。[评论索引](https://pivlu.com/api/reviews.json)

### 示例 3 · 公开内购定价

**问** “给我一款语言学习 App 在美区的消耗型内购参考，并标出不明确的档位。”

**答** **Duolingo** 的样本采集于 **2026-11-30 UTC**。美区 **Barrel of Gems (1200)** 标价 **USD 4.99**，类型为消耗型内购。同一公开列表里 **Super Duolingo** 的 **USD 9.99** 档未标明类型和计费周期。用原币种比较同类商品，决策前再核对当天商店价格。[公开定价记录](https://pivlu.com/flows/cards/ios_570060128.md)

### 示例 4 · 挑选并应用 255 套中的一套 UI 风格

**问** “做一个有唯一主操作和清楚历史页的阅读计时器，覆盖网站和手机。”

**答** 按 **2026-11-30** 的画廊快照选 **白垩留边**。浅色方案用 `background=#F7F7F2`，把 `accent=#265443` 留给主操作和运行状态，间距以 8 px 为步长。网站首屏突出运行中的计时器，手机四屏依次放计时首页、阅读详情、引导或付费说明、设置。与系统外观切换同步整组语义色，图表提供读屏摘要，四屏均用大字号复查布局。[白垩留边规范](styles/chalk-margins/DESIGN.md)

## 原创 UI 风格精选画廊

| | | | |
| --- | --- | --- | --- |
| [![白垩留边](assets/chalk-margins.webp)](styles/chalk-margins/DESIGN.md) 白垩留边 | [![朱砂排样](assets/vermilion-galley.webp)](styles/vermilion-galley/DESIGN.md) 朱砂排样 | [![黑曜遥测](assets/obsidian-telemetry.webp)](styles/obsidian-telemetry/DESIGN.md) 黑曜遥测 | [![抹茶日习](assets/matcha-habit.webp)](styles/matcha-habit/DESIGN.md) 抹茶日习 |
| [![电木工台](assets/bakelite-workbench.webp)](styles/bakelite-workbench/DESIGN.md) 电木工台 | [![柠黄通道](assets/citron-corridor.webp)](styles/citron-corridor/DESIGN.md) 柠黄通道 | [![霜面龙骨](assets/frosted-keel.webp)](styles/frosted-keel/DESIGN.md) 霜面龙骨 | [![群青车次](assets/ultramarine-timetable.webp)](styles/ultramarine-timetable/DESIGN.md) 群青车次 |

[查看 255 套风格分类目录](styles/INDEX.md)。每套都有网站与手机 App 四屏预览。样张均为示例界面，不代表任何真实产品。排版与视觉由 Fable 后续终审。

## App Store 上架预检 CLI

在你负责的 iOS 项目上运行本地只读扫描。Python 标准库即可运行，无需第三方依赖。

```sh
./cli/pivlu-preflight ./my-ios-app --lang zh --format json
./cli/pivlu-trial hot --args '{"cc":"us","chart":"top-free"}' --lang zh --limit 3
```

[上架预检清单](skills/pivlu/references/preflight.md)覆盖隐私清单、系统权限说明、商店元数据和购买流程。结合发布构建和苹果现行审核规则确认每个发现。

## 公开数据口径

| 覆盖规模 | 口径 |
| --- | --- |
| 13.8 万+ 款 App | 公开收录，榜单覆盖 150 个国家和地区 |
| 5,500+ 款 App | 有算法估算月收入与可用走势 |
| 95 万+ 条评论 | 包含 39 万+ 条两星及以下评论 |
| 2,700+ 条定价记录 | 公开内购，按应用与商店组合计数 |
| 255 套原创 UI 风格 | 每套覆盖网站和手机四屏，均为示例界面 |

Pivlu 以公开 App Store 榜单信号推算月收入，并用 TrustMRR 等公开真实数据校准算法。保留估算的币种、快照日期、区间与置信度。缺少估算就标缺失。评分数、评论样本、定价记录的覆盖范围各异，公开价格保留原币种与采集日期。[估算口径](https://pivlu.com/en/accuracy/) · [应用库](https://pivlu.com/en/apps/) · [内购定价](https://pivlu.com/flows/)

技能、原创设计素材和 CLI 使用 [MIT License](LICENSE)。
