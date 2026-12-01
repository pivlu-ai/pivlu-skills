# Apply a Pivlu design / 应用原创设计风格

The [style index](https://github.com/pivlu-ai/pivlu-skills/blob/main/styles/INDEX.md) groups 255 original visual specifications. Each `styles/<slug>/DESIGN.md` covers a website and four mobile screens. The previews are example interfaces and do not represent real products. Design rules can be reused under the repository license. Use original names, imagery, phrasing and content for the user's product. Respect other brands' names, logos, assets and distinctive trade dress.

[风格目录](https://github.com/pivlu-ai/pivlu-skills/blob/main/styles/INDEX.md)按类整理 255 套原创规范。每套有网站及手机四屏。样张均为示例界面，不代表任何真实产品。将设计规则用到自己的产品，创作新的名称、图像和文案，避免仿制真实品牌标识、资产及有识别度的整体界面。

## Choose and apply / 选择与落地

1. Capture the main user task, platform, content density and accessibility needs. Shortlist two or three entries by `category`, `mode` and semantic `palette` in the style index. 用主要任务、平台、内容密度与辅助功能筛选 2–3 套。
2. Read the selected `DESIGN.md` and inspect all five previews. Extract semantic color roles, type hierarchy, spacing, focus indicators and the rules for both themes. 核对规范和全部样张，提取色板、层级、间距与两套外观规则。
3. Map the web landing or dashboard to one primary task. Map the mobile set to home, detail, onboarding or purchase information, and settings. Adapt the tasks to the product. 网页围绕主任务组织，手机四屏对应首页、详情、引导或购买说明、设置。
4. Implement brand-neutral components using the user's own content. Check the narrow viewport, dark theme, long localized labels, text scaling, keyboard/assistive technology and empty/error states. 用实际产品内容检查小屏、长文案、深色、大字号、键盘与读屏及空态错误态。
5. Cite the chosen relative `DESIGN.md` path and name which choices were adapted. 交付时附规范路径与已调整的设计决策。

## Prompt template / 提示词模板

> Product: [name and target audience]. Primary task: [task]. Surfaces: [website plus four mobile screens]. Shortlist three Pivlu designs by density and accessibility. Choose one and open `styles/<slug>/DESIGN.md`. Extract color roles, type levels, spacing and interaction guidance. Apply them to original content and assets. Return a component plan and states for each screen, light and dark mappings, and the key accessibility checks. Link the exact design specification.

> 产品：[名称及用户]。主要任务：[任务]。交付：[网站和手机四屏]。按密度与辅助功能筛三套风格，选一套并读取对应的 `DESIGN.md`。提取色板语义、文字层级、间距和交互约束。用原创内容输出组件、页面状态、深浅色映射与辅助功能检查，附规范链接。
