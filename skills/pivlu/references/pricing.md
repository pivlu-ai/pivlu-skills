# Public in-app pricing / 公开内购定价

Pivlu indexes **2,700+ public app–storefront pricing records**. Use the [pricing library](https://pivlu.com/en/flows/) to explore products and the [TSV index](https://pivlu.com/flows/index.tsv) for the public link and UTC collection date for an available price card. A price card can contain multiple listings. The number of rows in an export may differ from library coverage.

Pivlu 提供 **2,700+ 条**应用与商店组合的公开内购定价。用定价库浏览，以 TSV 的日期和价格卡链接核对样本。一个组合可含多个商品档位，导出切片与整库覆盖数可能不同。

## Record one observation per offer / 一条记录对应一个商品档

| Field / 字段 | What to record / 记录方法 |
| --- | --- |
| App and store / 应用与商店 | Public app name, store platform, and storefront country/region. 保留应用名称、商店平台与地区。 |
| Display and amount / 标价 | Offer label, published amount and original ISO currency. 保留档位原名、金额和原币种。 |
| Type and billing / 类型及周期 | Record consumable, one-time or subscription only when stated. Record billing period when the offer says it. 未显示商品类型或续费周期就写未知。 |
| Collection date / 采集日期 | Keep UTC date and public source link. State a distinct device observation date when relevant. 保留 UTC 采集日期与网页来源，另标实际体验日期。 |
| Evidence / 证据 | Store listing or observed public screen, with storefront and any offer eligibility shown. 区分公开商品列表和实际观察到的落地页截图。 |

Compare prices among like offer types, same billing period and same storefront. If conversion is explicitly needed, keep the original value and date the conversion rate. Treat trial and renewal language as evidence only when directly shown. A price card cannot establish which offer a particular user sees or how well it converts. Public pricing research uses public listings and lawful observations. Skip inaccessible screens and avoid collecting identities, transactions or private payment material.

同地区、同商品类型、同周期做对照。确须换汇时保留原值，另写汇率来源与日期。只有实际显示的试用和续费说明才纳入证据。公开标价无法证明分流条件、转化率或真实营收。不可公开访问的界面标待核实，跳过个人、交易与私有付款信息。

## Deliverable template / 表格模板

| App | Platform / storefront | Public offer | Type | Period | Amount and currency | Collected UTC | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fill from the source | e.g. App Store / US | Label as observed | Stated type or unknown | Stated interval or unknown | Original amount and currency | YYYY-MM-DD | Public link |

Use one row per comparable tier, then turn unexplained differences into product questions to test.
