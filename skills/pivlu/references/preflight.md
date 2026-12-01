# iOS App Store preflight / iOS 上架预检

Use the repository's local Python CLI for projects you control. It reads recognized iOS build settings, manifests, localizations and source files. It checks patterns across native iOS and supported cross-platform frameworks. Keep the scan on your machine.

```sh
./cli/pivlu-preflight ./my-ios-app --lang en --format json
./cli/pivlu-preflight ./my-ios-app --lang zh --format md --review-notes
```

Use Python 3.8 or newer. A scan exits `2` on blocker findings. With `--strict`, warning findings also fail the check with exit `1`. Review diagnostics if no iOS project was identified or inputs could not be read. Read each result's `id`, `guideline`, `location` and `fix`. The scanner provides evidence for a manual review of the release archive and App Store Connect. [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

用 Python 3.8+ 对你负责的 iOS 项目做本地静态检查。结果按规则、文件与行号给出建议。退出码 2 表示阻断项，开启 `--strict` 后有警告时退出 1。若未识别工程或文件读取失败，先核对诊断信息。

## Privacy and permissions / 隐私与权限

- Inspect the actual release archive, extensions and third-party SDKs. Verify `PrivacyInfo.xcprivacy` is included where required and that required-reason API categories and approved reasons describe actual use. 核对发布归档、扩展与 SDK，确认清单打包位置与理由真实一致。 [Privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files) · [Required-reason APIs](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)
- Compare collected data, tracking flags, linked domains and the App Privacy responses against actual runtime flows. Confirm the privacy policy and any consent or withdrawal paths. 将 App Privacy 回答、数据收集、追踪标记、政策及同意机制与运行时行为核对。 [App Privacy details](https://developer.apple.com/app-store/app-privacy-details/)
- Verify relevant `Info.plist` purpose strings in the archive and each language. Test denied permissions and any later settings change. 逐语种复核系统权限理由、拒绝后行为与权限变更。

## Metadata and reviewer access / 元数据与审核入口

- Compare the store title, subtitle, description, screenshots and previews with the shipping build. Remove temporary copy and apply Apple's current field limits. 核对标题、副标题、描述、预览与发布版本，检查占位文案和字数限制。 [App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/)
- Check support and privacy links, age rating, availability and localization. Give reviewers exact steps to reach gated features and describe any setup they need in App Store Connect. 核对支持链接、隐私政策、年龄分级、地区与本地化。在审核备注注明访问受限功能的步骤。 [Complete review information](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)

## Purchase, auth and release behavior / 购买、登录与发布行为

- Verify product availability, restored purchases, subscription pricing and renewal terms under the relevant storefront rules. Test with the appropriate sandbox flow. 按目标商店核对内购可用、恢复购买、标价与续费条款，在沙盒验证。
- Verify in-app account deletion when users can create accounts. For third-party sign-in, check the applicable equivalent option requirement and exceptions. Review current storefront rules before using alternative purchase links. 确认账号删除、第三方登录等效项及例外，并按地区核对外链购买规定。
- Exercise a clean install, offline or denied access, and the routes you tell a reviewer to use. Confirm that development-only endpoints and diagnostics are absent from the shipping build. 实测全新安装、离线、拒绝访问与审核路径，检查发布版本的接口和调试设置。 [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
