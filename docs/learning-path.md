# 推理框架学习路径

建议主线：zero-to-sglang → nano-vLLM / mini-SGLang → vLLM 与 SGLang 源码对照 → 分布式与性能优化。

| 阶段 | 内容 | 可交付练习 |
| --- | --- | --- |
| 第1–2周 | Prefill/Decode、KV 容量、连续批处理 | 算清模型权重与 KV 占用；跑一次单并发基线 |
| 第3–4周 | nano-vLLM 调度、序列状态、KV 管理 | 跟踪一条请求，修改调度参数并解释 TTFT/TPOT 变化 |
| 第5–6周 | mini-SGLang 与课程 | 对比前缀复用；固定输入前缀验证缓存收益 |
| 第7–8周 | vLLM / SGLang 生产实现 | 在固定 commit 上绘制请求路径，标出调度、执行和返回位置 |
| 第9–10周 | TP/PP/DP、PD 分离、Mooncake | 对比通信量、KV 传输延迟与排队时间 |
| 第11–12周 | 多模态与性能可靠性 | 分开测图片下载、编码、Prefill、Decode；记录长稳斜率 |

版本与实现持续变化，源码笔记必须注明 commit、硬件、模型、参数和负载。性能比较固定 ISL/OSL、并发、缓存状态和统计口径。

## 官方入口

- [vLLM 文档](https://docs.vllm.ai/)、[官方博客](https://blog.vllm.ai/)
- [SGLang 文档](https://docs.sglang.ai/)、[zero-to-sglang](https://github.com/datawhalechina/zero-to-sglang)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)、[Mooncake](https://github.com/kvcache-ai/Mooncake)

## 面试复习输出

AI Infra：能解释调度策略、KV 生命周期、Roofline、通信瓶颈；能用 profiling 证据说明优化。
Agent：能讲清执行循环、工具参数校验、重试幂等、记忆与检索、上下文管理及评测。
每个题目都准备一段原理解释、一项实验和一个失败案例。自行拟定的练习题标为「原创练习」，不可标为公司真题。
