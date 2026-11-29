# 竞争格局分析（competition.md）

## 核心判断
SLIPE 面对的不是单一“编辑器”市场，而是本地轻量编辑、跨端 AI 编程代理与按需云开发环境三层相邻竞争：代表产品分别以性能与插件生态、内置协作与 AI、环境标准化与弹性资源建立选择理由。[1][2][3] 因此，SLIPE 不宜只以“更轻的 VS Code”或通用 AI CLI 正面切入，而应把差异化落在本地多格式文件工作流、可控的 AI 调用和可计量的云端接力上。

## 资料限制
专题稿未单列资料限制。

## 上述段落引用的参考资料
1. [Zed vs. Sublime Text](https://zed.dev/compare/sublime) — Zed Industries，2026-05-01
2. [Claude Code by Anthropic](https://claude.com/product/claude-code) — Anthropic，日期不详
3. [超高速で構築するクラウド開発環境（Codespaces）](https://github.co.jp/features/codespaces) — GitHub Japan，日期不详

# 重点企业研究（companies.md）

## 核心判断
代表厂商已经形成三类相互衔接的商业路径：微软以免费编辑器和开放扩展入口连接 Copilot 订阅及 Codespaces 云资源计费；Anthropic、OpenAI 与 Cursor 将代理能力纳入订阅、团队或企业服务；月之暗面的 Kimi Code CLI 则证明国内厂商已经交付可用的同类终端 AI 编程产品，因此 SLIPE 不应再把“国内 CLI 缺失”作为立项事实。[1][2][3][4][5][6]

开放入口并不等于全部能力开源：VS Code 的 `Code - OSS` 仓库和 Copilot Chat 扩展采用 MIT 许可，但微软发行版使用单独产品许可、Copilot 后端仍闭源；Codex CLI 开源，但其使用权益与 ChatGPT 付费套餐相连。SLIPE 更适合开放插件 API、CLI 与工作流接点，把模型服务、云资源和企业治理设计为可持续收费层，而非以“完全开源”替代商业模式。[1][4]

对 SLIPE 的进入顺序建议是先做轻量本地编辑/查看与文件关联工作流，再用 CLI 串联这些场景，随后提供受配额、释放和队列约束的临时 WorkSpace，最后才将桌面实时操作代理作为独立验证的研发方向。该顺序是由竞品已验证的交付与收费结构推导的规划建议，不代表已经证明 SLIPE 的用户需求或技术可行性。

| 代表企业 / 产品组合 | 行业位置与产品路线 | 开放生态与关键能力 | 已确认的商业化路径 |
|---|---|---|---|
| Microsoft：VS Code、Copilot、GitHub Codespaces | 免费通用编辑器连接 AI 服务与云开发环境；VS Code 支持调试、任务和版本控制，Codespaces 可在浏览器或桌面使用云端开发环境。[1][2] | `Code - OSS` 采用 MIT 许可；稳定扩展 API 支持第三方 AI 扩展和自带模型密钥，Codespaces 以 devcontainer 标准化环境。微软发行版与 Copilot 后端并非全部开源。[1][2] | VS Code 本体免费；Copilot 有免费档及付费订阅；Codespaces 官方页面列示按 VM 时长和存储计费，2 核 4GB 为 0.18 美元/小时、存储为 0.07 美元/GB/月。[1][2] |
| Anthropic：Claude Code | 以跨终端、桌面、Web 和 IDE 的编码代理覆盖代码理解、修改、测试、迁移及 issue 到 PR 工作流。[3] | 提供 GitHub、VS Code、JetBrains、Slack 等入口；强调权限设置、人工 steer/review 和长任务执行。[3] | Team 年付标价 20 美元/席位/月，面向 2—150 人团队，并列明每月最高 500 美元的池化 API credits；Enterprise 增加安全、用量与 ROI 分析、角色权限和支出限制。[3] |
| OpenAI：Codex CLI、Codex Cloud | 本地终端代理可读取、修改和运行所选目录中的代码，并可从终端发起 Cloud 任务。[4] | CLI 开源、以 Rust 构建；支持 MCP、子代理、非交互脚本、审批模式和多种模型/推理设置。[4] | ChatGPT Plus、Pro、Business、Edu 和 Enterprise 套餐包含 Codex；首次使用可选择 ChatGPT 账户或 API key 认证，所开页面未列具体套餐价格或 API 单价。[4] |
| Moonshot AI：Kimi Code CLI | 国内已交付的终端 AI Agent，可读写代码、执行 Shell、搜索文件和抓取网页，并依据反馈规划后续步骤。[5] | TypeScript 编写、npm 分发；支持 Kimi Code OAuth、Kimi Platform API key，也可配置 Anthropic、OpenAI、Google 等供应商；修改文件或执行 Shell 默认要求确认。[5] | 已确认 npm 产品交付以及自有账户和 Platform API 接入路径；所开页面未列价格，不能据此断言具体收费档位或收入规模。[5] |
| Cursor：AI 编辑器、云端代理、Bugbot | 以代理、云端自动化和 AI 代码审查构成从个人到团队的产品组合。[6] | 团队版提供内部规则、技能和插件的应用市场；企业版增加模型与 MCP 访问控制、审计日志和支出限制。[6] | 免费档为 0 美元/月，高级版为 30 美元/月，团队版为 30 美元起/用户/月；第三方模型按 API 标价另行计费，另有企业定制版。[6] |

## 资料限制
专题稿未单列资料限制。

## 上述段落引用的参考资料
1. [Visual Studio Code FAQ](https://code.visualstudio.com/docs/supporting/faq?ref=codebldr) — Microsoft，日期不详
2. [Codespaces | GitHub](https://github.co.jp/features/codespaces) — GitHub，日期不详
3. [Claude Code by Anthropic | AI coding agent and assistant](https://claude.com/product/claude-code) — Anthropic，日期不详
4. [Codex CLI](https://developers.openai.com/codex/cli) — OpenAI，日期不详
5. [开始使用 | Kimi Code CLI 文档](https://moonshotai.github.io/kimi-code/zh/guides/getting-started) — Moonshot AI，日期不详
6. [Cursor 定价](https://cursor.com/pricing) — Cursor，日期不详
