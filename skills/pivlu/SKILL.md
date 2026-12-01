---
name: pivlu
description: "Research App Store markets, chart ranks, early launches, low-star review themes and public in-app prices with Pivlu. Apply one of 255 original UI style specifications or run local iOS submission preflight. 用 Pivlu 做应用选品、早鸟与榜单研究、差评痛点和内购定价分析，选用 255 套原创 UI 风格或执行 iOS 上架预检。"
---

# Pivlu

Use [market.md](references/market.md) to plan App Store research and select a data source. Use [clients.md](references/clients.md) when the user needs to configure the free OAuth MCP. The read-only trial works without an account.

## Market workflow / 市场研究

1. Ask for the decision, storefront, comparison window and target category when these are missing and meaningful. Start with `apps`, `hot` or `list_early_apps`. Use `app_lookup` for an identified app and `search` for related Pivlu material. For full MCP, inspect the client's available tool schemas before sending a query.
2. Keep source, as-of date, storefront and field definition with each observation. Separate rank from ratings and the number of public review excerpts from a review total. Treat `small_team` and grades as Pivlu labels.
3. Label revenue as algorithmic estimated monthly App Store proceeds. Return original units and any interval or confidence. Leave missing fields missing. For negative reviews, report themes and sample counts, and turn findings into reproducible user-task hypotheses. Keep review text and reviewer identifiers out of deliverables.
4. For pricing, use [pricing.md](references/pricing.md). Keep each amount in the original currency with the storefront, product type, billing period if stated and collection date.

优先确定决策目标、地区、时间窗和赛道。查榜单、早鸟和应用详情时保留日期、来源、地区、字段口径。明确区分算法估算、公开标价、聚合统计和小样本线索。

## Original UI styles / 原创 UI 风格

Follow [design.md](references/design.md). Pick a style from the [repository style index](https://github.com/pivlu-ai/pivlu-skills/blob/main/styles/INDEX.md), then open exactly that style's `DESIGN.md`. Carry the semantic colors, type, spacing and interaction guidance into the user's brief. Specify the site and four mobile screens. Use the previews as fictional examples and keep product identity and content original.

## App Store preflight / 上架预检

Use [preflight.md](references/preflight.md) to scope a static scan of a project the user controls. The executable `cli/pivlu-preflight` is in the [full repository](https://github.com/pivlu-ai/pivlu-skills). Report actionable evidence by file and rule. Confirm App Store Connect metadata and actual release behavior with the user before treating the checklist as complete.
