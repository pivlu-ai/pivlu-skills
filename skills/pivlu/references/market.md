# Pivlu market research / Pivlu 市场研究

The [app index](https://pivlu.com/en/apps/) covers **138,000+ publicly listed apps** and charts across **150 countries and regions**. There are algorithmic monthly revenue estimates and available trends for **5,500+ apps**. Pivlu calibrates the model with public benchmarks and uses signals from public App Store charts. The public review index covers **950,000+ reviews**, including **390,000+ at two stars or below**. [Methodology](https://pivlu.com/en/accuracy/)

应用库收录 **13.8 万+ 款**，榜单覆盖 **150 个国家和地区**。**5,500+ 款**有算法估算月收入及可用走势。估算取自公开 App Store 榜单信号，并用公开真实数据校准。公开评论索引收录 **95 万+ 条**，其中 **39 万+ 条**为两星及以下。保留实际观测日期、币种和估算置信度。

## Pick a source / 选数据入口

| Job / 任务 | Read / 入口 | How to use / 读法 |
| --- | --- | --- |
| Screen niches / 找赛道 | [Directions / 研究方向](https://pivlu.com/en/dir/) and [app index / 应用库](https://pivlu.com/en/apps/) | State a category and a user task, then compare apps using consistent criteria. 明确赛道与用户任务，再按统一条件筛查。 |
| Find recent launches / 查早鸟 | [Early apps / 早鸟](https://pivlu.com/en/early/) | Use a 30- or 90-day launch window. Treat team size and early grades as classification signals. 用 30 天或 90 天时间窗，按团队与分档标记初筛。 |
| Compare storefront ranks / 比地区榜单 | [Charts / 榜单](https://pivlu.com/en/hot/) and [chart data / 榜单数据](https://pivlu.com/api/hot.json) | Hold chart type and snapshot date constant. Keep rank, country and chart name in each row. 同日期同榜型比排名，保留商店地区。 |
| Process a data extract / 读取数据切片 | [App snapshot / 应用快照](https://pivlu.com/api/apps.json) | Use the snapshot's `fields` order to map each column in `rows`. This export is a slice of the full index. 应用快照是切片，按实际字段顺序解析各列。 |
| Find review pain points / 挖差评痛点 | [Review index / 评论索引](https://pivlu.com/api/reviews.json) | Keep `updated_at`, `total_reviews`, `low_reviews` and the number of sample excerpts separately. Summarize recurring task failures without quoting review text. 分开报告更新时间、总体计数与样本计数，归纳问题时只写聚合主题。 |
| Read public in-app pricing / 查公开内购 | [Pricing index / 公开定价](https://pivlu.com/en/flows/) and [TSV index](https://pivlu.com/flows/index.tsv) | Keep product/storefront pairs, price in original currency and date. 以应用与商店地区组合比价，保留币种和日期。 |

## Trial without sign-in / 免登录试查

Use the site origin and send JSON to `POST /mcp/trial/call`. Each IP can make three calls per UTC calendar day. Set `limit` from 1 to 10 and `lang` to `en` or `zh`. Send one necessary query at a time. HTTP 429 means the quota is exhausted. Follow `Retry-After` where available. For ongoing use, use the [English setup page](https://pivlu.com/en/start/) or [中文接入页](https://pivlu.com/start/).

免登录试查只读。每 IP 每个 UTC 自然日 3 次，每次最多 10 行。浏览器 GET 不用于调用这个接口。成功时读 `tool`、`result` 和 `remaining`，返回记录通常在 `result.rows` 或 `result.results`。如果工具提供 `result.date` 就保留该快照日期。`app_lookup` 使用 `found` 判断是否命中。

```sh
pivlu_origin=https://pivlu.com
curl -fsS "${pivlu_origin}/mcp/trial/call" \
  -H 'Content-Type: application/json' \
  -d '{"tool":"list_early_apps","args":{"max_days":90,"small_team":true,"limit":3,"lang":"en"}}'
```

| Tool / 工具 | Main arguments / 主要参数 | What to retain / 应保留 |
| --- | --- | --- |
| `apps` | `q`, `cc` (two-letter country), `genre`, `days`, `exclude_games`, `small_team`, `sort` (`est`, `days`, `best`, `rating`, `rising`, `rating_growth`) | App identity, category, country, chart evidence, revenue estimate when present / 应用、分类、地区、榜单信号与可用估算 |
| `app_lookup` | `product_id` (store app identifier or app name) | Match flag, app name, storefront, date and any estimate or trend / 命中状态、应用、地区、日期与可用估算或趋势 |
| `hot` | `cc` (defaults to US), `chart` (`top-free`, `top-paid`, `top-grossing`) | Country, chart, rank and date / 地区、榜单、名次和日期 |
| `search` | `query` | Result title, source link and relevant content type / 结果标题、链接和内容类型 |
| `list_early_apps` | `max_days` (30 or 90), `small_team`, `grossing`, `grade` (`copyable`, `has_moat`, `avoid`) | Release date, team label, grade and rationale, estimate interval and confidence where available / 上架日、团队标记、分档与理由、可用估算区间和置信度 |

The free OAuth endpoint uses Streamable HTTP at the same origin under `/mcp`. Use [clients.md](clients.md) for configuration. On an authorized MCP connection read `tools/list` first. Full MCP also offers content lookup and directions such as `fetch`, `feed`, `directions`, `plays` and `story` when listed. Use the server's returned tool schemas as the contract.

## Return the evidence / 输出口径

For each finding, label the app, storefront and date. Use the chart observation as a market signal. Show `est_month_usd`, `low_usd`, `high_usd` and `confidence` together when those fields are present. Label the amount as estimated monthly App Store proceeds, and qualify trends by the dates actually observed. Keep paid downloads and in-app pricing separate from proceeds. Identify the next check a small team can do, such as observing one task on a prototype with target users.

逐条保留应用、地区和日期。金额标为 App Store 月收入估算，同时给出可用区间和置信度。分开说明排名、估算、商店商品标价和样本主题。缺数据就标缺失，最后给一个具体可验证动作。
