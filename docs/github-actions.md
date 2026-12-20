# GitHub Actions 自动更新

面经搜索、公开正文核验、分类与提交由仓库workflow运行，不再依赖ChatGPT定时任务。

| Workflow | 任务 | 时间 |
| --- | --- | --- |
| [Search and update AI interviews](../.github/workflows/research.yml) | Bing RSS与DuckDuckGo公开检索 + Codex实时搜索核验；更新JSON、全部索引并提交main | 每周三、六北京时间08:00 |
| [Refresh learning resources](../.github/workflows/refresh.yml) | 真实star/pushed_at刷新、校验和报告生成 | 每周三、六北京时间09:17 |

## 启用正文核验和自动发布

在仓库 **Settings → Secrets and variables → Actions → New repository secret** 添加 `OPENAI_API_KEY`，值为具有模型API访问和可用额度的OpenAI项目API Key。
ChatGPT订阅和浏览器登录不会自动给Actions提供API权限。不要把密钥提交到仓库、Issue或日志。

添加后进入 **Actions → Search and update AI interviews → Run workflow → main**。模型使用Codex默认模型，API调用按实际用量计费；单轮research最多45分钟。
未配置密钥时仍运行两引擎搜索，结果保存在运行页的 `discovery-evidence` 中。此时成功仅表示检索步骤完成，跳过正文核验与发布，保留上次成功核验日期。全部查询失败时任务报错并保留诊断记录。首次启用必须查看一次实际运行结果；仅提交workflow不代表面经采集已经成功。

## 执行与结果

1. 从最新main读取规则和数据，计算上次成功检查到本轮日期、重叠7天的查询窗口；公开两个搜索引擎失败时记录原因，不绕过挑战页。
2. 模型通过实时网页搜索读公开原帖/预览，逐条标注方向、岗位、主题及日期证据；候选单列，年份未知不入榜。
3. 研究与发布分成两个job；模型没有仓库写token，发布只接受五个白名单JSON，固定脚本校验并生成全部页面。研究阶段不能修改脚本和workflow。
4. 发布检查main仍等于研究起点；若有人并发编辑则停止，重新运行即可，绝不强推。两个workflow共用串行锁。
5. Actions运行页显示错误与总结；`discovery-evidence` artifact保留两引擎查询状态14天，成功的结构化JSON另存`researched-data` artifact。

公开搜索平台可能失效、限流或要求登录；自动模型分类也可能出错。以原帖与date_evidence为准，人工修订继续保留。统计仍为来源篇数，不是独立面试场次或全网概率。
