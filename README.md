[English](README.md) | [简体中文](README.zh-CN.md)

# Pivlu Skills

![Pivlu Skills overview with data coverage, setup steps, and sample web and mobile interfaces](assets/hero-en.png)

Pivlu is an open-source skill pack for App Store research, UI design and submission preflight. The Pivlu website and basic MCP are free to use. [Try a public query without signing in](#2-connect-pivlu-mcp) or see the [connection guide](https://pivlu.com/en/start/).

## Get started in three steps

### 1. Install the skill

```sh
npx skills add pivlu-ai/pivlu-skills
```

Use a current [Skills CLI runtime](https://github.com/vercel-labs/skills) and select your AI client when prompted. To also have the complete gallery and local CLI, clone the repository.

```sh
git clone https://github.com/pivlu-ai/pivlu-skills.git
cd pivlu-skills
npx skills add .
```

For a manual single-file install, run this from your client's skill directory. Use the full installation for the bundled reference files.

```sh
mkdir -p pivlu
curl -fsSL https://raw.githubusercontent.com/pivlu-ai/pivlu-skills/main/skills/pivlu/SKILL.md -o pivlu/SKILL.md
```

### 2. Connect Pivlu MCP

Add the free OAuth server `https://pivlu.com/mcp` as a remote Streamable HTTP MCP server. Authorize in your client when prompted. Use the [client guide](skills/pivlu/references/clients.md) for installation and troubleshooting.

To try without signing in, send a single public read-only query. The trial allows three calls per IP per UTC day and up to ten rows per call. [Trial arguments and response fields](skills/pivlu/references/market.md#trial-without-sign-in--免登录试查).

```sh
curl -fsS https://pivlu.com/mcp/trial/call \
  -H 'Content-Type: application/json' \
  -d '{"tool":"list_early_apps","args":{"max_days":30,"small_team":true,"limit":3,"lang":"en"}}'
```

| AI client | Quick setup | Configuration |
| --- | --- | --- |
| Claude Code | Run `bash configs/claude-code.sh`, then open `/mcp`. | [Shell script](configs/claude-code.sh) |
| Claude Desktop | Customize → Connectors → Add custom connector. Paste the server URL. | [Local bridge fallback](configs/claude-desktop.json) |
| Cursor | Add `.cursor/mcp.json`, then select Connect for Pivlu. | [JSON](configs/cursor-mcp.json) |
| OpenAI Codex CLI | Run `codex mcp add pivlu --url https://pivlu.com/mcp` and `codex mcp login pivlu`. | [TOML](configs/codex-config.toml) |
| Gemini CLI | Run `gemini mcp add --transport http pivlu https://pivlu.com/mcp`, then `/mcp auth pivlu`. | [JSON](configs/gemini-cli-settings.json) |
| TRAE | Settings → MCP → Add manually → Raw JSON. | [JSON](configs/trae-mcp.json) |
| Kimi Code CLI | Merge the config, then run `/mcp-config login pivlu` in the TUI. | [Setup steps](configs/kimi-mcp.md) |
| Windsurf | Open Cascade's MCP configuration, merge the snippet and refresh. | [JSON](configs/windsurf-mcp.json) |
| Cline | MCP Servers → Configure MCP Servers, then authorize OAuth. | [JSON](configs/cline-mcp.json) |
| VS Code Copilot | Chat: Open Customizations → MCP Servers → Add Server → HTTP, then Global → Copilot Global. | [Editor-managed JSON](configs/vscode-mcp.json) |

### 3. Ask a question

1. **Small-team opportunities.** “Find five apps released within 90 days that Pivlu flags as small-team products. Give release dates, category, storefront signals, estimated monthly proceeds with confidence if available, and one validation step each.”
2. **Review pain points.** “For three budgeting apps in the US storefront, group the available one- and two-star samples by task failure. Give sample sizes, review dates and two reproducible hypotheses. Keep the full review count distinct from the sample count.”
3. **Pricing references.** “Compare note-taking apps' public in-app prices in the US and Japan. Preserve amount, original currency, storefront and collection date. Mark the billing period unknown when the listing omits it.”
4. **Apply an original design.** “Shortlist three Pivlu styles for a quiet reading timer. Pick one after comparing color and hierarchy. Use its DESIGN.md to specify a website and four mobile screens, including dark mode and keyboard or screen-reader behavior.”
5. **Chart signals.** “Compare the productivity category across US and Japan charts for the same snapshot and chart type. Report ranks, storefronts, dates and coverage gaps. Explain which findings I can validate before building.”

## What you can investigate

Use charts and category filters to shortlist apps. Move from a shortlist to release dates, estimated proceeds and available trends. Use review excerpts as leads for usability tests and pricing records to frame comparable store listings. Start from a `DESIGN.md` when you have a product brief.

### Example 1 · Small-team early launches

**Question.** “Find a small-team launch from the last 90 days worth validating for a focused creative tool. Show the method.”

**Example answer.** On the **2026-11-30** early-app snapshot, **Chromagraph Camera** had `release_date=2026-10-20`, `days=41`, `small_team=true`, `team_status=small` and `grade=copyable`. Ask photographers to complete one image adjustment on a prototype and record where they get stuck. `small_team` and `grade` are Pivlu research labels. Read `est_month_usd`, the interval and `confidence` together if the tool returns them, and label the result as estimated monthly App Store proceeds in USD. [Early-app source](https://pivlu.com/early/ios_6803329435/)

### Example 2 · Negative reviews for a competitor

**Question.** “What should a streaming-app team test first based on its competitor's available two-star-and-below feedback?”

**Example answer.** For **Disney+**, the record updated **2026-11-30 UTC** contained `total_reviews=1753` and `low_reviews=1147` (one or two stars). The two available low-rating excerpts were from the US storefront. A coarse keyword pass found one playback-related excerpt. Add a test for resuming playback after an interrupted connection, then check a larger dated sample before estimating how common the issue is. The storefront here applies to the excerpt sample. Counts cover the Pivlu observation window. [Review index](https://pivlu.com/api/reviews.json)

### Example 3 · Public in-app pricing

**Question.** “Give me US price references for consumable purchases in a language app and flag ambiguous records.”

**Example answer.** For **Duolingo**, the US storefront snapshot collected **2026-11-30 UTC** lists **Barrel of Gems (1200)** at **USD 4.99** with type *consumable*. A **Super Duolingo** entry is listed at **USD 9.99** with type and period unspecified. Compare consumables separately from subscription listings. Keep these prices in USD and recheck the store for current offers. [Public price card](https://pivlu.com/flows/cards/ios_570060128.md)

### Example 4 · Apply one of the 255 UI styles

**Question.** “Design a reading timer for the web and mobile with one primary action and a clear history view. Choose a Pivlu style.”

**Example answer.** With the **2026-11-30** gallery snapshot, choose **Chalk Margins** over a denser dashboard for this brief. Its light palette uses `background=#F7F7F2` and `accent=#265443` on primary actions and active states. Use an 8 px spacing step. Put the active timer first on the website. For mobile, design the timer home, session details, onboarding or purchase information, and settings. Use the whole dark palette when the user changes appearance, label chart trends for screen readers, and test large text on every screen. [Chalk Margins specification](styles/chalk-margins/DESIGN.md)

## Original UI style gallery

| | | | |
| --- | --- | --- | --- |
| [![Chalk Margins](assets/chalk-margins.webp)](styles/chalk-margins/DESIGN.md) Chalk Margins | [![Vermilion Galley](assets/vermilion-galley.webp)](styles/vermilion-galley/DESIGN.md) Vermilion Galley | [![Obsidian Telemetry](assets/obsidian-telemetry.webp)](styles/obsidian-telemetry/DESIGN.md) Obsidian Telemetry | [![Matcha Habit](assets/matcha-habit.webp)](styles/matcha-habit/DESIGN.md) Matcha Habit |
| [![Bakelite Workbench](assets/bakelite-workbench.webp)](styles/bakelite-workbench/DESIGN.md) Bakelite Workbench | [![Citron Corridor](assets/citron-corridor.webp)](styles/citron-corridor/DESIGN.md) Citron Corridor | [![Frosted Keel](assets/frosted-keel.webp)](styles/frosted-keel/DESIGN.md) Frosted Keel | [![Ultramarine Timetable](assets/ultramarine-timetable.webp)](styles/ultramarine-timetable/DESIGN.md) Ultramarine Timetable |

The [style index](styles/INDEX.md) covers 255 specifications, each with a website and four mobile screens. The previews are example interfaces and do not represent real products. Fable will do the final layout and visual review.

## App Store submission preflight

Run the local, read-only, standard-library Python CLI against a project you control.

```sh
./cli/pivlu-preflight ./my-ios-app --lang en --format json
./cli/pivlu-trial hot --args '{"cc":"us","chart":"top-free"}' --limit 3
```

The [preflight checklist](skills/pivlu/references/preflight.md) covers privacy manifests, permission explanations, metadata and purchase flows. Confirm any finding against your release build and Apple's current rules.

## Data and estimates

| Coverage | Scope |
| --- | --- |
| 138,000+ apps | Indexed publicly listed apps with chart coverage in 150 countries and regions |
| 5,500+ apps | Algorithmic monthly revenue estimates and trends where observations are available |
| 950,000+ reviews | Indexed public reviews, including 390,000+ at two stars or below |
| 2,700+ pricing records | Public in-app pricing at the app–storefront level |
| 255 UI styles | Original website and mobile examples, with four mobile screens per style |

Pivlu models monthly App Store proceeds from public chart signals and calibrates the model using TrustMRR and other public benchmarks. Estimates are in USD where reported. Keep snapshot dates, intervals and confidence together. Missing estimates stay missing. Rating counts, review samples and pricing rows have different coverage. Public prices describe observed store listings in their original currency. [Estimate methodology](https://pivlu.com/en/accuracy/) · [App index](https://pivlu.com/en/apps/) · [Public pricing](https://pivlu.com/en/flows/)

The skill, original assets and CLI are provided under the [MIT License](LICENSE).
