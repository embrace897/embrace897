<div align="center">
<img src="./assets/refit-hero.svg" width="100%" alt="embrace897 — AI Agent 开源贡献主页" />

<!-- REFRESH:BEGIN -->
[![每日自动刷新](https://github.com/embrace897/embrace897/actions/workflows/update-contributions.yml/badge.svg?branch=main)](https://github.com/embrace897/embrace897/actions/workflows/update-contributions.yml)

最近刷新（北京时间）：**2027-01-02 18:35:28** · [查看本次运行](https://github.com/embrace897/embrace897/actions/runs/53285366134)

最近数据变更：**2027-01-02** · 计划每天 **11:23** 自动核实
<!-- REFRESH:END -->

[公开贡献](#公开贡献) · [代表性修复](#代表性修复) · [最近合并](#最近合并) · [学习记录](./docs/software-engineering-reflection.md)

<img src="./assets/refit-stats.svg" width="100%" alt="每日核实的公开已合并 PR 与仓库统计" />
</div>


<!-- CONTRIB:BEGIN -->
## 公开贡献

<p><img src="./assets/refit-chart.svg" width="100%" alt="公开已合并 PR 的仓库分布和按月合并趋势" /></p>

| 仓库 | 已合并 PR | 仓库 Stars |
| --- | ---: | ---: |
| [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) | 9 | 13,868 |
| [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI) | 2 | 10,685 |
| [microsoft/vscode-docs](https://github.com/microsoft/vscode-docs) | 1 | 6,727 |
| [Tencent/teamai-cli](https://github.com/Tencent/teamai-cli) | 11 | 6,121 |
| [langgenius/dify-official-plugins](https://github.com/langgenius/dify-official-plugins) | 10 | 647 |
| [openclaw/cookbook](https://github.com/openclaw/cookbook) | 3 | 41 |
| [RayenMlayeh/gsearch](https://github.com/RayenMlayeh/gsearch) | 1 | 11 |
| [Pactlane/monorepo](https://github.com/Pactlane/monorepo) | 1 | 0 |
| [ThalzeronLabs/ai-agent-starter](https://github.com/ThalzeronLabs/ai-agent-starter) | 5 | 0 |
<!-- CONTRIB:END -->

## 代表性修复

### Dify · 复用 LLM 客户端，保护活跃流

OpenAI 插件每次调用都新建客户端。为相同连接配置复用客户端，并在缓存淘汰时延迟关闭仍被调用或流占用的客户端。回归用例覆盖凭据隔离、并发获取、淘汰和流结束边界。[PR #4385](https://github.com/langgenius/dify-official-plugins/pull/4385)

### assistant-ui · 为持久化线程读取设置超时与重试

Durable 示例中的线程读取卡住时，会阻塞历史加载。为单次读取加入 5 秒超时、一次重试和失败日志，重试耗尽后回退到 Cloud history。[PR #11355](https://github.com/assistant-ui/assistant-ui/pull/11355)

### Tencent TeamAI CLI · 让损坏的发布记录可以重试

发布门禁曾把“记录文件存在”当作“已发布”。统一记录读取并校验时间戳，使损坏记录对应的会话重新进入待处理队列。[PR #2245](https://github.com/Tencent/teamai-cli/pull/2245)

<!-- PRS:BEGIN -->
## 最近合并

| 合并（UTC+8） | 仓库 | PR | 类型 | 增 / 删 | 文件 |
| --- | --- | --- | --- | ---: | ---: |
| 2027-01-02 | MervinPraison/PraisonAI | [#9132 · fix(ts): return early without calling rerank providers on empty documents](https://github.com/MervinPraison/PraisonAI/pull/9132) | `修复` | +27 / −5 | 2 |
| 2027-01-02 | RayenMlayeh/gsearch | [#10 · fix: list saved queries when an offline fixture is missing](https://github.com/RayenMlayeh/gsearch/pull/10) | `修复` | +11 / −1 | 2 |
| 2026-12-31 | MervinPraison/PraisonAI | [#8921 · fix(ts): preserve numeric periods in sentence chunks](https://github.com/MervinPraison/PraisonAI/pull/8921) | `修复` | +15 / −1 | 2 |
| 2026-12-28 | langgenius/dify-official-plugins | [#4541 · fix(general_chunk): fall back to literal delimiter on malformed escape sequences](https://github.com/langgenius/dify-official-plugins/pull/4541) | `修复` | +52 / −2 | 3 |
| 2026-12-25 | assistant-ui/assistant-ui | [#11632 · fix(react-langgraph): consumes removals across updates and history](https://github.com/assistant-ui/assistant-ui/pull/11632) | `修复` | +448 / −54 | 5 |
| 2026-12-23 | assistant-ui/assistant-ui | [#11556 · fix(react-pi): prevents orphan dialog events and unsafe timeouts](https://github.com/assistant-ui/assistant-ui/pull/11556) | `修复` | +91 / −12 | 4 |
| 2026-12-23 | assistant-ui/assistant-ui | [#11569 · fix(react-pi): clears reconnect timers on stream close](https://github.com/assistant-ui/assistant-ui/pull/11569) | `修复` | +92 / −4 | 3 |
| 2026-12-22 | assistant-ui/assistant-ui | [#11521 · fix(react-pi): run shutdown handlers before session disposal](https://github.com/assistant-ui/assistant-ui/pull/11521) | `修复` | +403 / −50 | 4 |

<details>
<summary>展开全部 43 个已合并 PR</summary>

| 合并（UTC+8） | 仓库 | PR | 类型 | 增 / 删 | 文件 |
| --- | --- | --- | --- | ---: | ---: |
| 2026-12-15 | assistant-ui/assistant-ui | [#11325 · fix(core): prunes settled entries and logs poll failures](https://github.com/assistant-ui/assistant-ui/pull/11325) | `修复` | +172 / −20 | 3 |
| 2026-12-15 | assistant-ui/assistant-ui | [#11333 · fix(core): marks aged cloud runs stale after paging](https://github.com/assistant-ui/assistant-ui/pull/11333) | `修复` | +259 / −14 | 5 |
| 2026-12-17 | assistant-ui/assistant-ui | [#11355 · fix(with-pydantic-ai-durable): durable reads time out and retry](https://github.com/assistant-ui/assistant-ui/pull/11355) | `修复` | +145 / −9 | 3 |
| 2026-12-17 | assistant-ui/assistant-ui | [#11338 · fix(with-pydantic-ai-durable): maps token failures to HTTP errors](https://github.com/assistant-ui/assistant-ui/pull/11338) | `修复` | +150 / −18 | 4 |
| 2026-12-17 | assistant-ui/assistant-ui | [#11343 · fix(with-pydantic-ai-durable): binds leases and guards fake Cloud errors](https://github.com/assistant-ui/assistant-ui/pull/11343) | `修复` | +53 / −24 | 1 |
| 2026-12-22 | assistant-ui/assistant-ui | [#11521 · fix(react-pi): run shutdown handlers before session disposal](https://github.com/assistant-ui/assistant-ui/pull/11521) | `修复` | +403 / −50 | 4 |
| 2026-12-23 | assistant-ui/assistant-ui | [#11569 · fix(react-pi): clears reconnect timers on stream close](https://github.com/assistant-ui/assistant-ui/pull/11569) | `修复` | +92 / −4 | 3 |
| 2026-12-23 | assistant-ui/assistant-ui | [#11556 · fix(react-pi): prevents orphan dialog events and unsafe timeouts](https://github.com/assistant-ui/assistant-ui/pull/11556) | `修复` | +91 / −12 | 4 |
| 2026-12-25 | assistant-ui/assistant-ui | [#11632 · fix(react-langgraph): consumes removals across updates and history](https://github.com/assistant-ui/assistant-ui/pull/11632) | `修复` | +448 / −54 | 5 |
| 2026-12-31 | MervinPraison/PraisonAI | [#8921 · fix(ts): preserve numeric periods in sentence chunks](https://github.com/MervinPraison/PraisonAI/pull/8921) | `修复` | +15 / −1 | 2 |
| 2027-01-02 | MervinPraison/PraisonAI | [#9132 · fix(ts): return early without calling rerank providers on empty documents](https://github.com/MervinPraison/PraisonAI/pull/9132) | `修复` | +27 / −5 | 2 |
| 2026-10-29 | microsoft/vscode-docs | [#10541 · Fix typo in subsessions release notes](https://github.com/microsoft/vscode-docs/pull/10541) | `文档` | +1 / −1 | 1 |
| 2026-11-26 | Tencent/teamai-cli | [#2031 · test(config): cover atomic config replacement failure](https://github.com/Tencent/teamai-cli/pull/2031) | `测试` | +10 / −0 | 1 |
| 2026-11-27 | Tencent/teamai-cli | [#1936 · fix(push): preserve FETCH_HEAD when refreshing a self-mode checkout](https://github.com/Tencent/teamai-cli/pull/1936) | `修复` | +21 / −12 | 3 |
| 2026-11-30 | Tencent/teamai-cli | [#2029 · fix(session): validate the search result limit](https://github.com/Tencent/teamai-cli/pull/2029) | `修复` | +19 / −2 | 2 |
| 2026-11-30 | Tencent/teamai-cli | [#2030 · test(dashboard): cover the Git read deadline on Windows](https://github.com/Tencent/teamai-cli/pull/2030) | `测试` | +26 / −1 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#1927 · fix(lint): resolve family facts imports on Windows](https://github.com/Tencent/teamai-cli/pull/1927) | `修复` | +8 / −3 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#1928 · test(hooks): resolve Git Bash for linked-worktree checks on Windows](https://github.com/Tencent/teamai-cli/pull/1928) | `测试` | +7 / −3 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#2116 · test(session): cover publication record replacement failures](https://github.com/Tencent/teamai-cli/pull/2116) | `测试` | +35 / −1 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#2117 · test(fs): cover atomic JSON replacement failure and retry](https://github.com/Tencent/teamai-cli/pull/2117) | `测试` | +40 / −0 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#2118 · test(knowledge): cover lock contention and fetch failure recovery](https://github.com/Tencent/teamai-cli/pull/2118) | `测试` | +46 / −0 | 1 |
| 2026-12-10 | Tencent/teamai-cli | [#2246 · fix(codebase): report invalid manifest scan timestamps](https://github.com/Tencent/teamai-cli/pull/2246) | `修复` | +41 / −3 | 2 |
| 2026-12-13 | Tencent/teamai-cli | [#2245 · fix(session): ignore malformed publication records](https://github.com/Tencent/teamai-cli/pull/2245) | `修复` | +57 / −5 | 3 |
| 2026-11-10 | langgenius/dify-official-plugins | [#4198 · fix(json_process): honor disabled path creation in JSON Insert](https://github.com/langgenius/dify-official-plugins/pull/4198) | `修复` | +39 / −2 | 3 |
| 2026-11-10 | langgenius/dify-official-plugins | [#4200 · fix(json_process): retain values in newly created array paths](https://github.com/langgenius/dify-official-plugins/pull/4200) | `修复` | +33 / −1 | 3 |
| 2026-11-10 | langgenius/dify-official-plugins | [#4201 · fix(json_process): retain scalar root updates in JSON Insert](https://github.com/langgenius/dify-official-plugins/pull/4201) | `修复` | +31 / −2 | 3 |
| 2026-11-10 | langgenius/dify-official-plugins | [#4204 · fix(general_chunk): preserve Unicode fixed separators](https://github.com/langgenius/dify-official-plugins/pull/4204) | `修复` | +23 / −2 | 3 |
| 2026-11-10 | langgenius/dify-official-plugins | [#4146 · fix(openai_api_compatible): restore structured output capability](https://github.com/langgenius/dify-official-plugins/pull/4146) | `修复` | +119 / −22 | 4 |
| 2026-12-13 | langgenius/dify-official-plugins | [#4385 · fix(openai): reuse LLM clients without interrupting active streams](https://github.com/langgenius/dify-official-plugins/pull/4385) | `修复` | +461 / −7 | 9 |
| 2026-12-18 | langgenius/dify-official-plugins | [#4478 · fix(chart): stop on empty data and handle invalid numeric input](https://github.com/langgenius/dify-official-plugins/pull/4478) | `修复` | +99 / −19 | 5 |
| 2026-12-22 | langgenius/dify-official-plugins | [#4446 · fix(bedrock): guard predefined Claude 4.6+ prefill and forward json_schema](https://github.com/langgenius/dify-official-plugins/pull/4446) | `修复` | +315 / −170 | 4 |
| 2026-12-22 | langgenius/dify-official-plugins | [#4492 · fix(bedrock): avoid empty think tags and strip think blocks in Converse history](https://github.com/langgenius/dify-official-plugins/pull/4492) | `修复` | +297 / −92 | 5 |
| 2026-12-28 | langgenius/dify-official-plugins | [#4541 · fix(general_chunk): fall back to literal delimiter on malformed escape sequences](https://github.com/langgenius/dify-official-plugins/pull/4541) | `修复` | +52 / −2 | 3 |
| 2026-11-05 | openclaw/cookbook | [#22 · fix: handle circular arrays in example output redaction](https://github.com/openclaw/cookbook/pull/22) | `修复` | +382 / −363 | 13 |
| 2026-11-14 | openclaw/cookbook | [#24 · fix: preserve prompt text in pnpm example commands](https://github.com/openclaw/cookbook/pull/24) | `修复` | +19 / −17 | 8 |
| 2026-11-21 | openclaw/cookbook | [#26 · fix(workbench): show run request failures](https://github.com/openclaw/cookbook/pull/26) | `修复` | +457 / −179 | 10 |
| 2027-01-02 | RayenMlayeh/gsearch | [#10 · fix: list saved queries when an offline fixture is missing](https://github.com/RayenMlayeh/gsearch/pull/10) | `修复` | +11 / −1 | 2 |
| 2026-11-16 | Pactlane/monorepo | [#205 · feat(web): add skip-to-content link](https://github.com/Pactlane/monorepo/pull/205) | `功能` | +7 / −1 | 1 |
| 2026-11-02 | ThalzeronLabs/ai-agent-starter | [#12 · fix: return no passages for non-positive search limits](https://github.com/ThalzeronLabs/ai-agent-starter/pull/12) | `修复` | +14 / −1 | 4 |
| 2026-11-02 | ThalzeronLabs/ai-agent-starter | [#13 · fix: reject mismatched embedding dimensions during search](https://github.com/ThalzeronLabs/ai-agent-starter/pull/13) | `修复` | +12 / −0 | 3 |
| 2026-11-02 | ThalzeronLabs/ai-agent-starter | [#9 · feat: filter evaluation cases and print Markdown reports](https://github.com/ThalzeronLabs/ai-agent-starter/pull/9) | `功能` | +41 / −4 | 3 |
| 2026-11-02 | ThalzeronLabs/ai-agent-starter | [#10 · feat: expose chunk size in all CLI entry points](https://github.com/ThalzeronLabs/ai-agent-starter/pull/10) | `功能` | +57 / −3 | 6 |
| 2026-11-02 | ThalzeronLabs/ai-agent-starter | [#11 · feat: cache chunk embeddings between index builds](https://github.com/ThalzeronLabs/ai-agent-starter/pull/11) | `功能` | +87 / −1 | 3 |

</details>

<details>
<summary>数据与贡献说明</summary>

每日北京时间 11:23 由 GitHub Actions 自动核实，最近一次数据变更为 2027-01-02。统计数据未变时保留数据变更日期，每次成功核实都会更新主页刷新时间。查询为 `is:pr is:merged is:public author:embrace897 -user:embrace897`，逐仓库核实计数。按账号命名空间排除本人名下仓库，组织归属未经判定。Stars 反映仓库关注度，行数为 PR 差异总量。类型依据 PR 标题及文档仓库分类。代表性修复根据原 PR 说明整理，部分贡献使用 AI 辅助实现与验证。

[查看刷新记录](https://github.com/embrace897/embrace897/actions/workflows/update-contributions.yml)

</details>
<!-- PRS:END -->