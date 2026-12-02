# AI Infra & Agent Learning Hub

LLM 推理框架学习资料与大厂 AI Infra / Agent 面经索引。源码、课程、面经分开收录，保留来源和核验状态。

[学习路线](docs/learning-path.md) · [收录规则](docs/update-policy.md) · [面经月报](interviews/README.md) · [原始数据](data/)

## 推理框架学习资料

star 为最近核验快照；组内按 star 降序。生产框架适合源码对照，教学实现适合起步。

### 学习实现

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [GeeeekExplorer/nano-vllm](https://github.com/GeeeekExplorer/nano-vllm) | 16,667 | 2026-12-02 | 读请求生命周期、调度与 KV 管理；实现一个最小实验。 |
| [sgl-project/mini-sglang](https://github.com/sgl-project/mini-sglang) | 5,693 | 2026-12-02 | 结合 SGLang 理解简化服务引擎；与生产实现对照。 |

### 系统课程

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [datawhalechina/zero-to-sglang](https://github.com/datawhalechina/zero-to-sglang) | 2,423 | 2026-12-02 | 按中英双语课程从推理概念走到源码和贡献。 |

### 生产框架

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 136,960 | 2026-12-02 | C/C++ 推理、量化和本地部署。 |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 97,988 | 2026-12-02 | 请求调度、分页 KV、前缀缓存、分布式执行。 |
| [sgl-project/sglang](https://github.com/sgl-project/sglang) | 39,275 | 2026-12-02 | 前缀复用、调度与多模态推理。 |
| [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | 15,173 | 2026-12-02 | GPU 推理优化、量化与部署。 |
| [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | 8,167 | 2026-12-02 | 模型压缩、部署与服务对比。 |

### 底层组件

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer) | 7,049 | 2026-12-02 | 从推理框架向注意力等 GPU kernel 下钻。 |

### 分布式组件

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake) | 7,175 | 2026-12-02 | KV 传输、缓存与 PD 分离。 |

### 论文索引

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [xlite-dev/Awesome-LLM-Inference](https://github.com/xlite-dev/Awesome-LLM-Inference) | 5,569 | 2026-12-02 | 按注意力、量化、并行方向追论文与代码。 |

### 面试学习库

| 项目 | Star | 核验日期 | 学什么 |
| --- | ---: | --- | --- |
| [Zchary1106/agent-interview-hub](https://github.com/Zchary1106/agent-interview-hub) | 1,037 | 2026-12-02 | 作为线索入口，面经真实性仍需回查原始来源。 |

## 最近发现的面经

按收录发现时间排序；旧文章新收录不代表近期面试。日期未知明确留空。

| 公司 | 来源 | 面试日期 | 发现日期 | 核验与类型 | 主题摘要 |
| --- | --- | --- | --- | --- | --- |
| 字节跳动 | [字节跳动 AI Agent研发工程师｜AI算力基础设施 27秋招面经](https://api-cdn.nowcoder.com/discuss/930155293864914944) | 未确认 | 2026-12-02 | 亲历分享（作者自述）；已读取原帖；经历真实性未独立证实 | 将 Agent 运行机制与后端基础串联，适合 Infra 与 Agent 交叉方向。 标签：Agent Runtime、Harness、Sandbox、MySQL |
| 阿里巴巴 | [阿里面经-阿里AI Agent开发岗面经-01](https://www.nowcoder.com/discuss/923739430513299456) | 2026-08-17 | 2026-12-02 | 二次汇总；已读取汇总正文；日期为其中一场自报面试日期，非帖子发布日期 | 汇总不同场次，覆盖检索、记忆、工具可靠性和效果评估。 标签：RAG、Memory、工具调用、容错 |
| 字节跳动 | [字节AI Infra实习面经 喜提人才库](https://www.nowcoder.com/feed/main/detail/b99b6a7c7ff54453a2451d43488ade5a) | 未确认 | 2026-12-02 | 亲历分享（作者自述）；已读取原帖；页面仅展示月日，年份未确认 | 侧重 Python 运行时、通信与张量布局基础。 标签：Python GIL、IPC、All-Reduce、张量并行 |
| 字节跳动 | [字节校招 AI infra后端面经](https://www.nowcoder.com/feed/main/detail/45814e935b894c4fb13d5a72c81e23a6) | 未确认 | 2026-12-02 | 亲历分享（作者自述）；已读取原帖；经历真实性未独立证实 | 围绕推理性能与缓存机制展开，也涉及 Agent 模块设计。 标签：推理加速、量化、KV Cache、前缀缓存 |


## 更新方式

GitHub Actions 刷新项目热度；联网搜索任务收集面经并回查来源。按月归档，同月持续更新。详见[更新规则](docs/update-policy.md)。
