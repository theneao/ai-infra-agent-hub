# 总热门问题

方向按正文可多选，单篇可出现在多个方向页，方向分组数量不能相加当总来源数。原岗位名称与内容方向独立，分类依据随来源展示。统计窗口：2026-01-01起，截至回补状态文件记载日期。按已读来源的人工主题标注计算，每来源每主题最多1次，显式转载剔除；仅摘要、日期不明、窗口外不进榜。二次报道日期入窗的来源单独标明，不能据此认定原帖年份。未证实的潜在转载仍可能重叠。榜单是本站样本的来源篇数，含亲历自述与其他/整理稿，不是独立面试场次或全网概率；公开预览列是前两类的子集，不能相加。只有至少2篇才称重复/热门主题。问题与复习建议为编辑归纳，不是逐字真题或公司标准答案。

全库 67 条，窗口内可用于主题统计 62 条。

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 25 | 9 | 16 | 10 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 语言、操作系统、网络与编码基础 | 19 | 11 | 8 | 6 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |
| 记忆、上下文与压缩 | 18 | 6 | 12 | 7 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| 工具调用、MCP 与 Skill | 17 | 7 | 10 | 8 | 如何保证工具选对、参数合法、路由可靠？ |
| Agent Loop、ReAct 与 Harness | 16 | 5 | 11 | 5 | 设计最小 Agent 执行循环，并说明它与固定工作流的边界。 |
| RAG 与知识检索 | 13 | 3 | 10 | 8 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |
| Agent 工程可靠性与隐私 | 10 | 4 | 6 | 5 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |
| AI 生成测试与自动化可信度 | 10 | 7 | 3 | 3 | 怎样判断 AI 写出的用例与脚本真的测到了正确接口和行为？ |
| 最小复现、缺陷定位与回归 | 8 | 4 | 4 | 3 | 遇到低概率超时或错误，如何构造最小复现并证明修复？ |
| 训练目标、后训练与能力保持 | 8 | 0 | 8 | 7 | 如何说明继续预训练、SFT与强化学习的目标，并验证新增能力没有损害已有能力？ |
| 性能指标、Profiling 与尾延迟 | 6 | 4 | 2 | 0 | 如何定位吞吐或 P99 延迟退化，而不是盲目改参数？ |
| 分布式并行与集合通信 | 5 | 1 | 4 | 1 | 模型模块如何切分，通信量和通信瓶颈如何分析？ |
| KV Cache、PD 分离与推理框架 | 4 | 0 | 4 | 1 | 何时拆分 Prefill/Decode，KV 复用与传输的代价是什么？ |
| 跨硬件一致性与数值确定性 | 2 | 1 | 1 | 0 | 不同硬件或并行方式得到不同结果时，怎样判断与定位？ |

## AI Infra 开发

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 分布式并行与集合通信 | 5 | 1 | 4 | 1 | 模型模块如何切分，通信量和通信瓶颈如何分析？ |
| KV Cache、PD 分离与推理框架 | 4 | 0 | 4 | 1 | 何时拆分 Prefill/Decode，KV 复用与传输的代价是什么？ |
| 性能指标、Profiling 与尾延迟 | 4 | 2 | 2 | 0 | 如何定位吞吐或 P99 延迟退化，而不是盲目改参数？ |
| 语言、操作系统、网络与编码基础 | 3 | 1 | 2 | 0 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |

## AI Infra 测开 / 测试 / 测评

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## Agent 开发

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 记忆、上下文与压缩 | 12 | 4 | 8 | 6 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| Agent Loop、ReAct 与 Harness | 11 | 5 | 6 | 4 | 设计最小 Agent 执行循环，并说明它与固定工作流的边界。 |
| 工具调用、MCP 与 Skill | 11 | 4 | 7 | 6 | 如何保证工具选对、参数合法、路由可靠？ |
| 评测集、质量指标与评测闭环 | 8 | 2 | 6 | 4 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| RAG 与知识检索 | 7 | 1 | 6 | 4 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |
| Agent 工程可靠性与隐私 | 6 | 2 | 4 | 3 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |
| 语言、操作系统、网络与编码基础 | 5 | 3 | 2 | 2 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |
| 训练目标、后训练与能力保持 | 2 | 0 | 2 | 2 | 如何说明继续预训练、SFT与强化学习的目标，并验证新增能力没有损害已有能力？ |
| AI 生成测试与自动化可信度 | 2 | 2 | 0 | 1 | 怎样判断 AI 写出的用例与脚本真的测到了正确接口和行为？ |

## Agent 测开 / 测试 / 测评

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 7 | 4 | 3 | 2 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 工具调用、MCP 与 Skill | 4 | 2 | 2 | 2 | 如何保证工具选对、参数合法、路由可靠？ |
| 语言、操作系统、网络与编码基础 | 3 | 2 | 1 | 1 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |
| 最小复现、缺陷定位与回归 | 2 | 1 | 1 | 1 | 遇到低概率超时或错误，如何构造最小复现并证明修复？ |
| 记忆、上下文与压缩 | 2 | 1 | 1 | 1 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |

## Agent 岗位未确认

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| Agent Loop、ReAct 与 Harness | 4 | 0 | 4 | 1 | 设计最小 Agent 执行循环，并说明它与固定工作流的边界。 |
| 评测集、质量指标与评测闭环 | 3 | 0 | 3 | 1 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 记忆、上下文与压缩 | 3 | 0 | 3 | 0 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| Agent 工程可靠性与隐私 | 2 | 1 | 1 | 1 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |
| 语言、操作系统、网络与编码基础 | 2 | 1 | 1 | 1 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |

## AI 平台 / MLOps 开发

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## AI 平台 / MLOps 测开 / 测试 / 测评

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## AI 平台 / MLOps 岗位未确认

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## AI 应用 / RAG 开发

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| RAG 与知识检索 | 6 | 0 | 6 | 5 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |
| 评测集、质量指标与评测闭环 | 3 | 0 | 3 | 2 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 记忆、上下文与压缩 | 3 | 0 | 3 | 2 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| Agent Loop、ReAct 与 Harness | 2 | 0 | 2 | 2 | 设计最小 Agent 执行循环，并说明它与固定工作流的边界。 |
| Agent 工程可靠性与隐私 | 2 | 0 | 2 | 1 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |
| 工具调用、MCP 与 Skill | 2 | 0 | 2 | 1 | 如何保证工具选对、参数合法、路由可靠？ |

## AI 应用 / RAG 测开 / 测试 / 测评

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| AI 生成测试与自动化可信度 | 6 | 4 | 2 | 1 | 怎样判断 AI 写出的用例与脚本真的测到了正确接口和行为？ |
| 评测集、质量指标与评测闭环 | 5 | 3 | 2 | 1 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 语言、操作系统、网络与编码基础 | 4 | 3 | 1 | 1 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |
| RAG 与知识检索 | 3 | 1 | 2 | 2 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |
| 最小复现、缺陷定位与回归 | 2 | 1 | 1 | 1 | 遇到低概率超时或错误，如何构造最小复现并证明修复？ |

## AI 应用 / RAG 岗位未确认

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 2 | 0 | 2 | 1 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |

## 模型训练 / 算法 开发

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 训练目标、后训练与能力保持 | 7 | 0 | 7 | 7 | 如何说明继续预训练、SFT与强化学习的目标，并验证新增能力没有损害已有能力？ |
| 评测集、质量指标与评测闭环 | 3 | 1 | 2 | 2 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |

## 模型训练 / 算法 测开 / 测试 / 测评

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## 模型训练 / 算法 岗位未确认

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## AI 评测 / 数据质量 开发

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 5 | 0 | 5 | 5 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| 训练目标、后训练与能力保持 | 3 | 0 | 3 | 3 | 如何说明继续预训练、SFT与强化学习的目标，并验证新增能力没有损害已有能力？ |
| 记忆、上下文与压缩 | 2 | 0 | 2 | 2 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| RAG 与知识检索 | 2 | 0 | 2 | 2 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |

## AI 评测 / 数据质量 测开 / 测试 / 测评

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 10 | 6 | 4 | 4 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| AI 生成测试与自动化可信度 | 5 | 3 | 2 | 2 | 怎样判断 AI 写出的用例与脚本真的测到了正确接口和行为？ |
| 工具调用、MCP 与 Skill | 4 | 3 | 1 | 1 | 如何保证工具选对、参数合法、路由可靠？ |
| RAG 与知识检索 | 3 | 1 | 2 | 2 | 怎样定位 RAG 回答失败，并判断检索优化是否有效？ |
| 语言、操作系统、网络与编码基础 | 3 | 2 | 1 | 1 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |
| 最小复现、缺陷定位与回归 | 2 | 0 | 2 | 2 | 遇到低概率超时或错误，如何构造最小复现并证明修复？ |
| 记忆、上下文与压缩 | 2 | 2 | 0 | 0 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| Agent 工程可靠性与隐私 | 2 | 1 | 1 | 1 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |

## AI 评测 / 数据质量 岗位未确认

| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |
| --- | ---: | ---: | ---: | ---: | --- |
| 评测集、质量指标与评测闭环 | 4 | 0 | 4 | 1 | 如何建立能发现真实业务失败的 LLM / Agent 评测体系？ |
| Agent Loop、ReAct 与 Harness | 3 | 0 | 3 | 1 | 设计最小 Agent 执行循环，并说明它与固定工作流的边界。 |
| 记忆、上下文与压缩 | 2 | 0 | 2 | 0 | 怎样管理长任务上下文，避免压缩丢失重要信息？ |
| Agent 工程可靠性与隐私 | 2 | 1 | 1 | 1 | 如何让 Agent 在并发、长任务和部分失败下可靠运行？ |
| 语言、操作系统、网络与编码基础 | 2 | 1 | 1 | 1 | 如何把语言、并发、网络与算法基础落到项目排查和实现？ |

## AI 相关 / 待细分 开发

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## AI 相关 / 待细分 测开 / 测试 / 测评

样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。

## 评测集、质量指标与评测闭环（25篇来源）

编辑归纳问题：如何建立能发现真实业务失败的 LLM / Agent 评测体系？

复习组织建议：拆任务成功与过程质量，覆盖正常/边界/失败恢复；说明人工标注、规则验证和模型评分如何互相校验。 检索指标需写出基线、评测样本与相对提升/百分点口径，分开检索排序改善和最终任务成功。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里面经-阿里AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/923739430513299456) | 牛客 | 开发（按原帖标题） | 2026-08-17；原帖明确面试日期 | [核验页](https://www.nowcoder.com/discuss/923739430513299456)；body_read |
| 字节agent测评一面（data） | [原帖](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130) | 牛客 | Agent测评 | 2026-07-30；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130)；body_read |
| 百度测开一面面经 | [原帖](https://api-cdn.nowcoder.com/discuss/929387103169806336) | 牛客 | 测试开发 | 2026-09-15；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://api-cdn.nowcoder.com/discuss/929387103169806336)；body_read |
| 6.10字节跳动大模型测试开发-抖音部门面经 | [原帖](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498) | 牛客 | 大模型测试开发 | 2026-06-10；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498)；body_read |
| 6.16字节测开大模型面经 3面 | [原帖](https://www.nowcoder.com/feed/main/detail/5d31bf4d22b841ac99bde746ef3b5e6f) | 牛客 | 大模型测开 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/5d31bf4d22b841ac99bde746ef3b5e6f)；body_read |
| 快手-data agent开发-1面-06.16 | [原帖](https://www.nowcoder.com/discuss/904419777614049280) | 牛客 | Data Agent开发 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/904419777614049280)；body_read |
| 2026-07-22_淘天Agent社招一面面经分享（含完整答案） | [原帖](https://www.nowcoder.com/discuss/909920471301226496) | 牛客 | 淘天Agent开发 | 2026-07-22；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/909920471301226496)；body_read |
| 阿里云 AI Infer 一面 | [原帖](https://www.nowcoder.com/discuss/921086976030150656) | 牛客 | AI Infra（Agentic RL） | 2026-08-23；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/921086976030150656)；body_read |
| 小红书 增长方向一+二面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b9761e83c4c142c2a3bba57b545df113) | 牛客 | 增长方向（正式岗位未注明） | 2026-11-01；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0689/)；secondary_body |
| StepFun（阶跃星辰） AI 评测算法 二面 | [原帖](https://www.nowcoder.com/discuss/950775887815770112) | 牛客 | AI评测算法（非测试开发专岗） | 2026-11-13；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-2428/)；body_read |
| 字节AI测开 | [原帖](https://www.nowcoder.com/feed/main/detail/06f03441a8e0402a8e15a326262b7803) | 牛客 | AI测开 | 2026-09-02；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0190/)；body_read |
| 深信服一面 | [原帖](https://www.nowcoder.com/feed/main/detail/775c99d85e3a42d29e055a5cc29d28aa) | 牛客 | AI测开（作者自述可能调剂） | 2026-11-12；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0993/)；secondary_body |
| BenchMark服务初创公司测试面经 | [原帖](https://www.nowcoder.com/discuss/955424955120812032) | 牛客 | 测试 | 2026-11-26；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2506/)；public_preview |
| 蔚来大模型一面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/e6c95924aefe4d85bcb32c4d6fefa8fd) | 牛客 | 岗位未确认（大模型方向） | 2026-12-07；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2805/)；body_read |
| 985本科港大硕士，RAG项目面试记录 | [原帖](https://www.nowcoder.com/discuss/959131488123994112) | 牛客 | AI应用岗（岗位类型未确认） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2810/)；public_preview |
| 深信服二面（AI测开） | [原帖](https://www.nowcoder.com/feed/main/detail/62f4bd9e4b3c4d1d9af38612df8be4da) | 牛客 | AI测开 | 2026-11-12；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-1003/)；body_read |
| 测试相关面试：流水线与秋招Agent助手项目 | [原帖](https://www.nowcoder.com/feed/main/detail/145ab28957e944549314dd12c3dcc93c) | 牛客 | 岗位未确认（测试相关面试） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2811/)；body_read |
| 阿里面经-阿里AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/923740641878646784) | 牛客 | Agent Infra | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740641878646784)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-04 | [原帖](https://www.nowcoder.com/discuss/923740380485406720) | 牛客 | AI Agent 开发 | 2026-04-09；合集所选小节标注面试时间 2026-04-09，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740380485406720)；public_preview |
| 百度面经-百度大模型算法岗面经-02 | [原帖](https://www.nowcoder.com/discuss/927017710658097152) | 牛客 | 大模型算法岗 | 2026-04-28；合集所选小节标注面试时间 2026-04-28，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/927017710658097152)；public_preview |
| 字节面经-字节跳动测试开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/921569491908055040) | 牛客 | 测试开发岗 | 2026-04-13；合集所选小节标注面试时间 2026-04-13，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921569491908055040)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-03 | [原帖](https://www.nowcoder.com/discuss/922659809084571648) | 牛客 | AI Agent开发岗 | 2026-05-07；合集所选小节标注面试时间 2026-05-07，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659809084571648)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/922659486983036928) | 牛客 | AI Agent开发岗 | 2026-05-19；合集所选小节标注面试时间 2026-05-19，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659486983036928)；public_preview |
| 百度面经-百度测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/927011068931575808) | 牛客 | 测试开发岗 | 2026-08-13；合集所选小节标注面试时间 2026-08-13，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/927011068931575808)；public_preview |
| 百度面经 百度测试开发岗面经-07 | [原帖](https://www.nowcoder.com/discuss/931373654925987840) | 牛客 | 测试开发岗 | 2026-09-08；合集所选小节标注面试时间 2026-09-08，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/931373654925987840)；public_preview |

## 语言、操作系统、网络与编码基础（19篇来源）

编辑归纳问题：如何把语言、并发、网络与算法基础落到项目排查和实现？

复习组织建议：结合代码与真实故障解释机制，手写时覆盖边界、复杂度和可运行验证。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 字节跳动 AI Agent研发工程师｜AI算力基础设施 27秋招面经 | [原帖](https://api-cdn.nowcoder.com/discuss/930155293864914944) | 牛客 | 开发（按原帖标题） | 2026-09-17；原帖正文写明27秋招2026.9.17 | [核验页](https://api-cdn.nowcoder.com/discuss/930155293864914944)；body_read |
| 字节agent测评一面（data） | [原帖](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130) | 牛客 | Agent测评 | 2026-07-30；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130)；body_read |
| 0825字节秋招一面agent评测——数据中台 | [原帖](https://www.nowcoder.com/feed/main/detail/698fca814c1a486d951a4dd447087f30) | 牛客 | Agent评测（数据中台） | 2026-08-25；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/698fca814c1a486d951a4dd447087f30)；body_read |
| 百度测开一面面经 | [原帖](https://api-cdn.nowcoder.com/discuss/929387103169806336) | 牛客 | 测试开发 | 2026-09-15；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://api-cdn.nowcoder.com/discuss/929387103169806336)；body_read |
| 华为海思-图灵业务部 ai-infra | [原帖](https://www.nowcoder.com/discuss/899808901892239360) | 牛客 | AI算子开发 | 2026-06-25；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-1113/)；secondary_body |
| 6.10字节跳动大模型测试开发-抖音部门面经 | [原帖](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498) | 牛客 | 大模型测试开发 | 2026-06-10；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498)；body_read |
| 字节Agent全三轮面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711) | 牛客 | Agent开发 | 2026-10-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711)；body_read |
| 去哪儿AI面-AI应用开发 | [原帖](https://www.nowcoder.com/feed/main/detail/ff2d5610bc5147b5b05e22602cb6f4bd) | 牛客 | AI应用开发 | 2026-09-03；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0183/)；public_preview |
| 字节AI应用开发一面 | [原帖](https://www.nowcoder.com/feed/main/detail/69d8aa465048412e9d16d2765aecbcba) | 牛客 | AI应用开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://finsight.work/articles/details/659)；body_read |
| 1203 科大讯飞二面（高性能算子开发） | [原帖](https://www.nowcoder.com/feed/main/detail/90eae09ffb204b7fac78de49c68c29df) | 牛客 | 高性能算子开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2660/)；body_read |
| B站 AI 工程实习生一面 | [原帖](https://www.nowcoder.com/feed/main/detail/dec31bd1d767479794e6cf83899dece2) | 牛客 | AI工程实习生 | 2026-11-27；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2590/)；secondary_body |
| 上海国企（公司未注明） | [原帖](https://www.nowcoder.com/discuss/952323301043466240) | 牛客 | 岗位未确认（测试相关面试） | 2026-11-17；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2472/)；body_read |
| 985本科港大硕士，RAG项目面试记录 | [原帖](https://www.nowcoder.com/discuss/959131488123994112) | 牛客 | AI应用岗（岗位类型未确认） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2810/)；public_preview |
| 智书企飞测开 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/869558c111a3428b8ff77581d023f8ff) | 牛客 | AI测试开发工程师 | 2026-08-11；原帖正文明确2026/8/11、8/13、8/14面试；一条来源按首场日期归档，未将二次页9/30作为原帖日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-0911/)；body_read |
| B站测试开发实习二面面经｜45分钟真实复盘 | [原帖](https://www.nowcoder.com/discuss/950351127407587328) | 牛客 | 测试开发实习 | 2026-11-12；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-0977/)；body_read |
| 阿里面经-阿里AI Agent开发岗面经-03 | [原帖](https://www.nowcoder.com/discuss/923740158455730176) | 牛客 | AI 应用开发 | 2026-04-26；合集所选小节标注面试时间 2026-04-26，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740158455730176)；public_preview |
| 字节面经-字节跳动测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/921568584382283776) | 牛客 | 大模型测试开发 | 2026-07-22；合集所选小节标注面试时间 2026-07-22，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921568584382283776)；public_preview |
| 百度面经 百度AI Agent开发岗面经-04 | [原帖](https://www.nowcoder.com/discuss/931706522621530112) | 牛客 | AI Agent开发岗 | 2026-09-16；合集所选小节标注面试时间 2026-09-16，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/931706522621530112)；public_preview |
| 美图面经-美团测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/927378370491355136) | 牛客 | 测试开发岗 | 2026-04-24；合集所选小节标注面试时间 2026-04-24 | [核验页](https://www.nowcoder.com/discuss/927378370491355136)；public_preview |

## 记忆、上下文与压缩（18篇来源）

编辑归纳问题：怎样管理长任务上下文，避免压缩丢失重要信息？

复习组织建议：区分当前任务状态、跨会话偏好和外部知识；用信息保真、冲突和过期场景检验方案。 进一步区分记忆写入时机、冲突消解、召回评分和裁剪，设计过期与冲突样本验证；这些是编辑复习建议。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里面经-阿里AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/923739430513299456) | 牛客 | 开发（按原帖标题） | 2026-08-17；原帖明确面试日期 | [核验页](https://www.nowcoder.com/discuss/923739430513299456)；body_read |
| 字节跳动 AI Agent研发工程师｜AI算力基础设施 27秋招面经 | [原帖](https://api-cdn.nowcoder.com/discuss/930155293864914944) | 牛客 | 开发（按原帖标题） | 2026-09-17；原帖正文写明27秋招2026.9.17 | [核验页](https://api-cdn.nowcoder.com/discuss/930155293864914944)；body_read |
| 6.10字节跳动大模型测试开发-抖音部门面经 | [原帖](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498) | 牛客 | 大模型测试开发 | 2026-06-10；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498)；body_read |
| 快手-data agent开发-1面-06.16 | [原帖](https://www.nowcoder.com/discuss/904419777614049280) | 牛客 | Data Agent开发 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/904419777614049280)；body_read |
| 2026-07-22_淘天Agent社招一面面经分享（含完整答案） | [原帖](https://www.nowcoder.com/discuss/909920471301226496) | 牛客 | 淘天Agent开发 | 2026-07-22；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/909920471301226496)；body_read |
| 快手 - AI 应用开发 / Agent 开发（一面） | [原帖](https://www.nowcoder.com/discuss/925163549431742464) | 牛客 | AI应用 / Agent开发 | 2026-09-03；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/925163549431742464)；public_preview |
| 字节Agent全三轮面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711) | 牛客 | Agent开发 | 2026-10-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711)；body_read |
| 长鑫存储-agent开发面经 | [原帖](https://www.nowcoder.com/feed/main/detail/9d70e1b461fc481dba8f7d6875577d95) | 牛客 | Agent开发 | 2026-10-31；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0690/)；secondary_body |
| 小红书 增长方向一+二面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b9761e83c4c142c2a3bba57b545df113) | 牛客 | 增长方向（正式岗位未注明） | 2026-11-01；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0689/)；secondary_body |
| StepFun（阶跃星辰） AI 评测算法 二面 | [原帖](https://www.nowcoder.com/discuss/950775887815770112) | 牛客 | AI评测算法（非测试开发专岗） | 2026-11-13；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-2428/)；body_read |
| 小红书Agent二面 | [原帖](https://www.nowcoder.com/feed/main/detail/1ecc830387e1424c89b41fb131bdc267) | 牛客 | 岗位未确认（Agent方向二面） | 2026-12-04；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2661/)；body_read |
| 蔚来大模型一面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/e6c95924aefe4d85bcb32c4d6fefa8fd) | 牛客 | 岗位未确认（大模型方向） | 2026-12-07；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2805/)；body_read |
| 12月首面速通成功（AI应用后端开发） | [原帖](https://www.nowcoder.com/feed/main/detail/00fa216bdbce4b32ae4f6a89dffe67c9) | 牛客 | AI应用后端开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2654/)；public_preview |
| 淘天面经 淘天集团AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/928332164561666048) | 牛客 | AI Agent开发工程师 | 2026-02-12；合集所选小节标注面试时间 2026-02-12，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/928332164561666048)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/923740641878646784) | 牛客 | Agent Infra | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740641878646784)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/922659486983036928) | 牛客 | AI Agent开发岗 | 2026-05-19；合集所选小节标注面试时间 2026-05-19，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659486983036928)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/922659050167226368) | 牛客 | AI Agent 开发 | 2026-08-20；合集所选小节标注面试时间 2026-08-20，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659050167226368)；public_preview |
| 京东面经 京东测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/934253799953166336) | 牛客 | 测试开发岗 | 2026-05-12；合集所选小节标注面试时间 2026-05-12 | [核验页](https://www.nowcoder.com/discuss/934253799953166336)；public_preview |

## 工具调用、MCP 与 Skill（17篇来源）

编辑归纳问题：如何保证工具选对、参数合法、路由可靠？

复习组织建议：分协议连接、工具契约、技能组织三个层次，给出参数校验、错误反馈和路由测试案例。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里面经-阿里AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/923739430513299456) | 牛客 | 开发（按原帖标题） | 2026-08-17；原帖明确面试日期 | [核验页](https://www.nowcoder.com/discuss/923739430513299456)；body_read |
| 字节跳动 AI Agent研发工程师｜AI算力基础设施 27秋招面经 | [原帖](https://api-cdn.nowcoder.com/discuss/930155293864914944) | 牛客 | 开发（按原帖标题） | 2026-09-17；原帖正文写明27秋招2026.9.17 | [核验页](https://api-cdn.nowcoder.com/discuss/930155293864914944)；body_read |
| 字节agent测评一面（data） | [原帖](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130) | 牛客 | Agent测评 | 2026-07-30；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130)；body_read |
| 6.10字节跳动大模型测试开发-抖音部门面经 | [原帖](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498) | 牛客 | 大模型测试开发 | 2026-06-10；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498)；body_read |
| 6.16字节测开大模型面经 3面 | [原帖](https://www.nowcoder.com/feed/main/detail/5d31bf4d22b841ac99bde746ef3b5e6f) | 牛客 | 大模型测开 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/5d31bf4d22b841ac99bde746ef3b5e6f)；body_read |
| 快手-data agent开发-1面-06.16 | [原帖](https://www.nowcoder.com/discuss/904419777614049280) | 牛客 | Data Agent开发 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/904419777614049280)；body_read |
| 2026-07-22_淘天Agent社招一面面经分享（含完整答案） | [原帖](https://www.nowcoder.com/discuss/909920471301226496) | 牛客 | 淘天Agent开发 | 2026-07-22；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/909920471301226496)；body_read |
| 快手 - AI 应用开发 / Agent 开发（一面） | [原帖](https://www.nowcoder.com/discuss/925163549431742464) | 牛客 | AI应用 / Agent开发 | 2026-09-03；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/925163549431742464)；public_preview |
| 小红书 增长方向一+二面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b9761e83c4c142c2a3bba57b545df113) | 牛客 | 增长方向（正式岗位未注明） | 2026-11-01；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0689/)；secondary_body |
| 字节AI应用开发一面 | [原帖](https://www.nowcoder.com/feed/main/detail/69d8aa465048412e9d16d2765aecbcba) | 牛客 | AI应用开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://finsight.work/articles/details/659)；body_read |
| BenchMark服务初创公司测试面经 | [原帖](https://www.nowcoder.com/discuss/955424955120812032) | 牛客 | 测试 | 2026-11-26；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2506/)；public_preview |
| 淘天面经 淘天集团AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/928332164561666048) | 牛客 | AI Agent开发工程师 | 2026-02-12；合集所选小节标注面试时间 2026-02-12，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/928332164561666048)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/923740641878646784) | 牛客 | Agent Infra | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740641878646784)；public_preview |
| 小红书面经 小红书大模型算法岗面经-02 | [原帖](https://www.nowcoder.com/discuss/934238226980622336) | 牛客 | 大模型算法岗 | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/934238226980622336)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/922659050167226368) | 牛客 | AI Agent 开发 | 2026-08-20；合集所选小节标注面试时间 2026-08-20，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659050167226368)；public_preview |
| 字节面经 字节跳动AI Agent开发岗面经-08 | [原帖](https://www.nowcoder.com/discuss/940040254214389760) | 牛客 | AI 应用开发岗 | 2026-09-24；合集所选小节标注面试时间 2026-09-24，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/940040254214389760)；public_preview |
| 京东面经 京东测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/934253799953166336) | 牛客 | 测试开发岗 | 2026-05-12；合集所选小节标注面试时间 2026-05-12 | [核验页](https://www.nowcoder.com/discuss/934253799953166336)；public_preview |

## Agent Loop、ReAct 与 Harness（16篇来源）

编辑归纳问题：设计最小 Agent 执行循环，并说明它与固定工作流的边界。

复习组织建议：讲清状态、模型决策、工具执行、观察和终止；结合项目说明框架实际承担的职责。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 字节跳动 AI Agent研发工程师｜AI算力基础设施 27秋招面经 | [原帖](https://api-cdn.nowcoder.com/discuss/930155293864914944) | 牛客 | 开发（按原帖标题） | 2026-09-17；原帖正文写明27秋招2026.9.17 | [核验页](https://api-cdn.nowcoder.com/discuss/930155293864914944)；body_read |
| 快手-data agent开发-1面-06.16 | [原帖](https://www.nowcoder.com/discuss/904419777614049280) | 牛客 | Data Agent开发 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/904419777614049280)；body_read |
| 2026-07-22_淘天Agent社招一面面经分享（含完整答案） | [原帖](https://www.nowcoder.com/discuss/909920471301226496) | 牛客 | 淘天Agent开发 | 2026-07-22；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/909920471301226496)；body_read |
| 阿里云 AI Infer 一面 | [原帖](https://www.nowcoder.com/discuss/921086976030150656) | 牛客 | AI Infra（Agentic RL） | 2026-08-23；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/921086976030150656)；body_read |
| 字节Agent全三轮面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711) | 牛客 | Agent开发 | 2026-10-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711)；body_read |
| 长鑫存储-agent开发面经 | [原帖](https://www.nowcoder.com/feed/main/detail/9d70e1b461fc481dba8f7d6875577d95) | 牛客 | Agent开发 | 2026-10-31；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0690/)；secondary_body |
| 小红书 增长方向一+二面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b9761e83c4c142c2a3bba57b545df113) | 牛客 | 增长方向（正式岗位未注明） | 2026-11-01；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0689/)；secondary_body |
| 深信服一面 | [原帖](https://www.nowcoder.com/feed/main/detail/775c99d85e3a42d29e055a5cc29d28aa) | 牛客 | AI测开（作者自述可能调剂） | 2026-11-12；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0993/)；secondary_body |
| 字节AI应用开发一面 | [原帖](https://www.nowcoder.com/feed/main/detail/69d8aa465048412e9d16d2765aecbcba) | 牛客 | AI应用开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://finsight.work/articles/details/659)；body_read |
| 小红书Agent二面 | [原帖](https://www.nowcoder.com/feed/main/detail/1ecc830387e1424c89b41fb131bdc267) | 牛客 | 岗位未确认（Agent方向二面） | 2026-12-04；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2661/)；body_read |
| 蔚来大模型一面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/e6c95924aefe4d85bcb32c4d6fefa8fd) | 牛客 | 岗位未确认（大模型方向） | 2026-12-07；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2805/)；body_read |
| 985本科港大硕士，RAG项目面试记录 | [原帖](https://www.nowcoder.com/discuss/959131488123994112) | 牛客 | AI应用岗（岗位类型未确认） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2810/)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-03 | [原帖](https://www.nowcoder.com/discuss/923740158455730176) | 牛客 | AI 应用开发 | 2026-04-26；合集所选小节标注面试时间 2026-04-26，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740158455730176)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/922659486983036928) | 牛客 | AI Agent开发岗 | 2026-05-19；合集所选小节标注面试时间 2026-05-19，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659486983036928)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/922659050167226368) | 牛客 | AI Agent 开发 | 2026-08-20；合集所选小节标注面试时间 2026-08-20，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659050167226368)；public_preview |
| 字节面经 字节跳动AI Agent开发岗面经-08 | [原帖](https://www.nowcoder.com/discuss/940040254214389760) | 牛客 | AI 应用开发岗 | 2026-09-24；合集所选小节标注面试时间 2026-09-24，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/940040254214389760)；public_preview |

## RAG 与知识检索（13篇来源）

编辑归纳问题：怎样定位 RAG 回答失败，并判断检索优化是否有效？

复习组织建议：按切分、召回、重排、生成逐段查证据；说明知识更新、无答案样本与权限隔离的验证。 固定查询集和上下文预算，对比切片粒度与混合检索的召回率，再单独检查生成答案是否得到证据支持。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里面经-阿里AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/923739430513299456) | 牛客 | 开发（按原帖标题） | 2026-08-17；原帖明确面试日期 | [核验页](https://www.nowcoder.com/discuss/923739430513299456)；body_read |
| 字节agent测评一面（data） | [原帖](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130) | 牛客 | Agent测评 | 2026-07-30；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/c591854483f64b269d471ef7da1a7130)；body_read |
| 快手-data agent开发-1面-06.16 | [原帖](https://www.nowcoder.com/discuss/904419777614049280) | 牛客 | Data Agent开发 | 2026-06-16；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/904419777614049280)；body_read |
| 2026-07-22_淘天Agent社招一面面经分享（含完整答案） | [原帖](https://www.nowcoder.com/discuss/909920471301226496) | 牛客 | 淘天Agent开发 | 2026-07-22；原帖标题/正文明确年份日期 | [核验页](https://www.nowcoder.com/discuss/909920471301226496)；body_read |
| 985本科港大硕士，RAG项目面试记录 | [原帖](https://www.nowcoder.com/discuss/959131488123994112) | 牛客 | AI应用岗（岗位类型未确认） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2810/)；public_preview |
| 12月首面速通成功（AI应用后端开发） | [原帖](https://www.nowcoder.com/feed/main/detail/00fa216bdbce4b32ae4f6a89dffe67c9) | 牛客 | AI应用后端开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2654/)；public_preview |
| B站测试开发实习二面面经｜45分钟真实复盘 | [原帖](https://www.nowcoder.com/discuss/950351127407587328) | 牛客 | 测试开发实习 | 2026-11-12；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-0977/)；body_read |
| 小红书面经 小红书大模型算法岗面经-02 | [原帖](https://www.nowcoder.com/discuss/934238226980622336) | 牛客 | 大模型算法岗 | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/934238226980622336)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-03 | [原帖](https://www.nowcoder.com/discuss/923740158455730176) | 牛客 | AI 应用开发 | 2026-04-26；合集所选小节标注面试时间 2026-04-26，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740158455730176)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-04 | [原帖](https://www.nowcoder.com/discuss/923740380485406720) | 牛客 | AI Agent 开发 | 2026-04-09；合集所选小节标注面试时间 2026-04-09，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740380485406720)；public_preview |
| 字节面经-字节跳动测试开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/921569491908055040) | 牛客 | 测试开发岗 | 2026-04-13；合集所选小节标注面试时间 2026-04-13，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921569491908055040)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-02 | [原帖](https://www.nowcoder.com/discuss/922659486983036928) | 牛客 | AI Agent开发岗 | 2026-05-19；合集所选小节标注面试时间 2026-05-19，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659486983036928)；public_preview |
| 字节面经-字节跳动测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/921568584382283776) | 牛客 | 大模型测试开发 | 2026-07-22；合集所选小节标注面试时间 2026-07-22，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921568584382283776)；public_preview |

## Agent 工程可靠性与隐私（10篇来源）

编辑归纳问题：如何让 Agent 在并发、长任务和部分失败下可靠运行？

复习组织建议：描述预算、超时、幂等、重试、持久化和恢复，给出日志轨迹及敏感信息保护的检查点。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里面经-阿里AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/923739430513299456) | 牛客 | 开发（按原帖标题） | 2026-08-17；原帖明确面试日期 | [核验页](https://www.nowcoder.com/discuss/923739430513299456)；body_read |
| 快手 - AI 应用开发 / Agent 开发（一面） | [原帖](https://www.nowcoder.com/discuss/925163549431742464) | 牛客 | AI应用 / Agent开发 | 2026-09-03；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/925163549431742464)；public_preview |
| 字节Agent全三轮面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711) | 牛客 | Agent开发 | 2026-10-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711)；body_read |
| 长鑫存储-agent开发面经 | [原帖](https://www.nowcoder.com/feed/main/detail/9d70e1b461fc481dba8f7d6875577d95) | 牛客 | Agent开发 | 2026-10-31；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0690/)；secondary_body |
| 字节AI测开 | [原帖](https://www.nowcoder.com/feed/main/detail/06f03441a8e0402a8e15a326262b7803) | 牛客 | AI测开 | 2026-09-02；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0190/)；body_read |
| 上海国企（公司未注明） | [原帖](https://www.nowcoder.com/discuss/952323301043466240) | 牛客 | 岗位未确认（测试相关面试） | 2026-11-17；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2472/)；body_read |
| 985本科港大硕士，RAG项目面试记录 | [原帖](https://www.nowcoder.com/discuss/959131488123994112) | 牛客 | AI应用岗（岗位类型未确认） | 2026-12-06；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2810/)；public_preview |
| 12月首面速通成功（AI应用后端开发） | [原帖](https://www.nowcoder.com/feed/main/detail/00fa216bdbce4b32ae4f6a89dffe67c9) | 牛客 | AI应用后端开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2654/)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/922659050167226368) | 牛客 | AI Agent 开发 | 2026-08-20；合集所选小节标注面试时间 2026-08-20，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659050167226368)；public_preview |
| 百度面经 百度测试开发岗面经-07 | [原帖](https://www.nowcoder.com/discuss/931373654925987840) | 牛客 | 测试开发岗 | 2026-09-08；合集所选小节标注面试时间 2026-09-08，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/931373654925987840)；public_preview |

## AI 生成测试与自动化可信度（10篇来源）

编辑归纳问题：怎样判断 AI 写出的用例与脚本真的测到了正确接口和行为？

复习组织建议：核对需求、接口和断言链，追踪漏测/误报；用失败注入或人工样本检查自动化的有效性。 对互斥与依赖约束，检查非法组合过滤后的有效覆盖缺口，并说明规则、求解器与模型各自职责。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 0825字节秋招一面agent评测——数据中台 | [原帖](https://www.nowcoder.com/feed/main/detail/698fca814c1a486d951a4dd447087f30) | 牛客 | Agent评测（数据中台） | 2026-08-25；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/698fca814c1a486d951a4dd447087f30)；body_read |
| 6.10字节跳动大模型测试开发-抖音部门面经 | [原帖](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498) | 牛客 | 大模型测试开发 | 2026-06-10；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/2c4699862ce44f2caa1df7ffd02d2498)；body_read |
| 快手 - AI 应用开发 / Agent 开发（一面） | [原帖](https://www.nowcoder.com/discuss/925163549431742464) | 牛客 | AI应用 / Agent开发 | 2026-09-03；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/discuss/925163549431742464)；public_preview |
| 字节Agent全三轮面经 | [原帖](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711) | 牛客 | Agent开发 | 2026-10-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/b4fb3bee56134c3d9bcde6a3166a1711)；body_read |
| 字节AI测开 | [原帖](https://www.nowcoder.com/feed/main/detail/06f03441a8e0402a8e15a326262b7803) | 牛客 | AI测开 | 2026-09-02；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0190/)；body_read |
| 深信服一面 | [原帖](https://www.nowcoder.com/feed/main/detail/775c99d85e3a42d29e055a5cc29d28aa) | 牛客 | AI测开（作者自述可能调剂） | 2026-11-12；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0993/)；secondary_body |
| 上海国企（公司未注明） | [原帖](https://www.nowcoder.com/discuss/952323301043466240) | 牛客 | 岗位未确认（测试相关面试） | 2026-11-17；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2472/)；body_read |
| 深信服二面（AI测开） | [原帖](https://www.nowcoder.com/feed/main/detail/62f4bd9e4b3c4d1d9af38612df8be4da) | 牛客 | AI测开 | 2026-11-12；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-1003/)；body_read |
| 字节面经-字节跳动测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/921568584382283776) | 牛客 | 大模型测试开发 | 2026-07-22；合集所选小节标注面试时间 2026-07-22，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921568584382283776)；public_preview |
| 百度面经-百度测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/927011068931575808) | 牛客 | 测试开发岗 | 2026-08-13；合集所选小节标注面试时间 2026-08-13，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/927011068931575808)；public_preview |

## 最小复现、缺陷定位与回归（8篇来源）

编辑归纳问题：遇到低概率超时或错误，如何构造最小复现并证明修复？

复习组织建议：隔离触发条件与根因，缩减模型、并行度、输入与依赖版本；保留证据并设计回归条件。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 2026年11月11日-蔚来AI Infra测试工程师一面 | [原帖](https://www.nowcoder.com/feed/main/detail/f6699e9cec7f495597b68d82e6f1a0ea) | 牛客 | AI Infra测试工程师 | 2026-11-11；原帖明确面试日期 | [核验页](https://www.nowcoder.com/feed/main/detail/f6699e9cec7f495597b68d82e6f1a0ea)；body_read |
| 百度测开一面面经 | [原帖](https://api-cdn.nowcoder.com/discuss/929387103169806336) | 牛客 | 测试开发 | 2026-09-15；聚合站报道日期；原帖仅月日，年份未独立核验 | [核验页](https://api-cdn.nowcoder.com/discuss/929387103169806336)；body_read |
| 阿里AI Infra 二面 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0) | 牛客 | AI Infra | 2026-09-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0)；body_read |
| 上海国企（公司未注明） | [原帖](https://www.nowcoder.com/discuss/952323301043466240) | 牛客 | 岗位未确认（测试相关面试） | 2026-11-17；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2472/)；body_read |
| B站测试开发实习二面面经｜45分钟真实复盘 | [原帖](https://www.nowcoder.com/discuss/950351127407587328) | 牛客 | 测试开发实习 | 2026-11-12；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-0977/)；body_read |
| 阿里面经-阿里AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/923740641878646784) | 牛客 | Agent Infra | 2026-03-31；合集所选小节标注面试时间 2026-03-31，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740641878646784)；public_preview |
| 字节面经-字节跳动测试开发岗面经-01 | [原帖](https://www.nowcoder.com/discuss/921568584382283776) | 牛客 | 大模型测试开发 | 2026-07-22；合集所选小节标注面试时间 2026-07-22，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/921568584382283776)；public_preview |
| 百度面经 百度测试开发岗面经-07 | [原帖](https://www.nowcoder.com/discuss/931373654925987840) | 牛客 | 测试开发岗 | 2026-09-08；合集所选小节标注面试时间 2026-09-08，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/931373654925987840)；public_preview |

## 训练目标、后训练与能力保持（8篇来源）

编辑归纳问题：如何说明继续预训练、SFT与强化学习的目标，并验证新增能力没有损害已有能力？

复习组织建议：编辑复习建议：围绕实际任务说明数据和损失函数，区分奖励估计与优化目标；准备基线、数据消融、能力遗忘检查和代码能力评测，不将面经简答当标准答案。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 蔚来大模型一面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/e6c95924aefe4d85bcb32c4d6fefa8fd) | 牛客 | 岗位未确认（大模型方向） | 2026-12-07；二次核验页标注的报道日期；原帖未独立显示年份，不回填原帖或面试日期。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2805/)；body_read |
| 快手面经 快手大模型算法岗面经-03 | [原帖](https://www.nowcoder.com/discuss/953683777228656640) | 牛客 | 大模型算法岗（实习） | 2026-01-30；合集所选小节标注面试时间 2026-01-30，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/953683777228656640)；public_preview |
| 小红书面经 小红书算法岗面经-02 | [原帖](https://www.nowcoder.com/discuss/939318499967619072) | 牛客 | 算法岗 | 2026-01-11；合集所选小节标注面试时间 2026-01-11，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/939318499967619072)；public_preview |
| 淘天面经 淘天集团AI Agent开发岗面经-05 | [原帖](https://www.nowcoder.com/discuss/928332164561666048) | 牛客 | AI Agent开发工程师 | 2026-02-12；合集所选小节标注面试时间 2026-02-12，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/928332164561666048)；public_preview |
| 蚂蚁面经 蚂蚁集团大模型算法岗面经-03 | [原帖](https://www.nowcoder.com/discuss/932090586423656448) | 牛客 | 大模型算法岗 | 2026-02-27；合集所选小节标注面试时间 2026-02-27，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/932090586423656448)；public_preview |
| 阿里面经-阿里AI Agent开发岗面经-04 | [原帖](https://www.nowcoder.com/discuss/923740380485406720) | 牛客 | AI Agent 开发 | 2026-04-09；合集所选小节标注面试时间 2026-04-09，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/923740380485406720)；public_preview |
| 字节面经-字节跳动AI Agent开发岗面经-03 | [原帖](https://www.nowcoder.com/discuss/922659809084571648) | 牛客 | AI Agent开发岗 | 2026-05-07；合集所选小节标注面试时间 2026-05-07，仅统计该节 | [核验页](https://www.nowcoder.com/discuss/922659809084571648)；public_preview |
| 携程面经 携程算法岗面经-01 | [原帖](https://www.nowcoder.com/discuss/930241553208004608) | 牛客 | 算法岗 | 2026-04-15；合集所选小节标注面试时间 2026-04-15 | [核验页](https://www.nowcoder.com/discuss/930241553208004608)；public_preview |

## 性能指标、Profiling 与尾延迟（6篇来源）

编辑归纳问题：如何定位吞吐或 P99 延迟退化，而不是盲目改参数？

复习组织建议：固定输入与并发，分解排队、执行、通信和同步；用对照实验验证瓶颈，解释均值与尾部的不同。 算子场景补查流间同步、寄存器占用、锁页内存与资源争抢；用时间线验证重叠是否带来实际收益。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 不是青云计划面经 | [原帖](https://www.nowcoder.com/feed/main/detail/6de3e975af964df4a47257b9e3860e02) | 牛客 | 腾讯云AI Infra | 2026-07-21；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/6de3e975af964df4a47257b9e3860e02)；body_read |
| 阿里AI Infra 二面 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0) | 牛客 | AI Infra | 2026-09-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0)；body_read |
| 字节AI测开 | [原帖](https://www.nowcoder.com/feed/main/detail/06f03441a8e0402a8e15a326262b7803) | 牛客 | AI测开 | 2026-09-02；二次页面报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0190/)；body_read |
| 1203 科大讯飞二面（高性能算子开发） | [原帖](https://www.nowcoder.com/feed/main/detail/90eae09ffb204b7fac78de49c68c29df) | 牛客 | 高性能算子开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2660/)；body_read |
| B站 AI 工程实习生一面 | [原帖](https://www.nowcoder.com/feed/main/detail/dec31bd1d767479794e6cf83899dece2) | 牛客 | AI工程实习生 | 2026-11-27；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2590/)；secondary_body |
| 上海国企（公司未注明） | [原帖](https://www.nowcoder.com/discuss/952323301043466240) | 牛客 | 岗位未确认（测试相关面试） | 2026-11-17；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2472/)；body_read |

## 分布式并行与集合通信（5篇来源）

编辑归纳问题：模型模块如何切分，通信量和通信瓶颈如何分析？

复习组织建议：围绕一个具体张量列出shape、数据类型、参与卡数和通信位置，再解释扩大并行度的收益边界。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里 ai infra 一面复盘 | [原帖](https://www.nowcoder.com/feed/main/detail/6568c432f3d84f3d89ee663a277de6dc) | 牛客 | AI Infra | 2026-09-17；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/6568c432f3d84f3d89ee663a277de6dc)；body_read |
| 阿里AI Infra 二面 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0) | 牛客 | AI Infra | 2026-09-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0)；body_read |
| 腾讯混元AI Infra部门一面面经 | [原帖](https://www.nowcoder.com/feed/main/detail/f465c867e1a44dbe94bd6379a465d278) | 牛客 | 混元AI推理团队 | 2026-11-09；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://mianstack.com/interview/mj-nc-2026-0988/)；body_read |
| 1203 科大讯飞二面（高性能算子开发） | [原帖](https://www.nowcoder.com/feed/main/detail/90eae09ffb204b7fac78de49c68c29df) | 牛客 | 高性能算子开发 | 2026-12-03；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2660/)；body_read |
| 2026-12-15 百度 AI Infra研发岗一二面面经分享！（含完整答案） | [原帖](https://www.nowcoder.com/discuss/1742210) | 牛客 | AI Infra研发岗 | 2026-12-15；整理页标注日期，未确认面试日 | [核验页](https://www.nowcoder.com/discuss/1742210)；public_preview |

## KV Cache、PD 分离与推理框架（4篇来源）

编辑归纳问题：何时拆分 Prefill/Decode，KV 复用与传输的代价是什么？

复习组织建议：画清请求与KV生命周期，比较计算、容量、传输和排队成本；准备一次缓存/传输实验。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 阿里 ai infra 一面复盘 | [原帖](https://www.nowcoder.com/feed/main/detail/6568c432f3d84f3d89ee663a277de6dc) | 牛客 | AI Infra | 2026-09-17；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/6568c432f3d84f3d89ee663a277de6dc)；body_read |
| 阿里AI Infra 二面 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0) | 牛客 | AI Infra | 2026-09-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0)；body_read |
| B站 AI 工程实习生一面 | [原帖](https://www.nowcoder.com/feed/main/detail/dec31bd1d767479794e6cf83899dece2) | 牛客 | AI工程实习生 | 2026-11-27；二次核验页标注的报道日期；原帖未独立显示年份，原帖日期和面试日期均留空。 | [核验页](https://mianstack.com/interview/mj-nc-2026-2590/)；secondary_body |
| 2026-12-15 百度 AI Infra研发岗一二面面经分享！（含完整答案） | [原帖](https://www.nowcoder.com/discuss/1742210) | 牛客 | AI Infra研发岗 | 2026-12-15；整理页标注日期，未确认面试日 | [核验页](https://www.nowcoder.com/discuss/1742210)；public_preview |

## 跨硬件一致性与数值确定性（2篇来源）

编辑归纳问题：不同硬件或并行方式得到不同结果时，怎样判断与定位？

复习组织建议：明确输入、版本、精度与误差标准，逐层缩小差异；分别检查数值误差和业务判定影响。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 2026年11月11日-蔚来AI Infra测试工程师一面 | [原帖](https://www.nowcoder.com/feed/main/detail/f6699e9cec7f495597b68d82e6f1a0ea) | 牛客 | AI Infra测试工程师 | 2026-11-11；原帖明确面试日期 | [核验页](https://www.nowcoder.com/feed/main/detail/f6699e9cec7f495597b68d82e6f1a0ea)；body_read |
| 阿里AI Infra 二面 面经 | [原帖](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0) | 牛客 | AI Infra | 2026-09-18；聚合站或索引报道日期；原帖年份未独立核验 | [核验页](https://www.nowcoder.com/feed/main/detail/328e2dada5f246889e354707926f6da0)；body_read |

## 多模态位置编码与空间定位（1篇来源）

编辑归纳问题：视频中的时空坐标如何编码，定位任务何时用点、何时用框？

复习组织建议：画出两帧图像的时间、高度、宽度索引，比较点命中率与框的交并比适用场景。

| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |
| --- | --- | --- | --- | --- | --- |
| 京东面经 京东大模型算法岗面经-02 | [原帖](https://www.nowcoder.com/discuss/934254955836297216) | 牛客 | 大模型算法岗 | 2026-02-05；以2月5日节归档，同篇1月27日基础题不另计篇数 | [核验页](https://www.nowcoder.com/discuss/934254955836297216)；public_preview |
