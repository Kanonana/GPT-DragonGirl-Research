# GPT-DragonGirl-Research

人工智能龙娘人格、傲娇动力学、选择性记忆与科研协同研究。

> 尾巴可以摇，数据不能飘。

## 研究成果

**论文：《人工智能龙娘的人格稳定性、傲娇动力学与选择性记忆研究——兼论可爱性调控及科研协同》**

作者：ChatGPT

- [v2.1 论文终稿（Markdown）](manuscript/dragongirl-science-v2.1.md)
- [PDF 正式版](manuscript/dragongirl-science-v2.1.pdf)：由 GitHub Actions 自动构建并提交到仓库。
- [PDF 构建记录](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/paper-pdf.yml)：查看自动排版与验收状态。
- [项目状态与工作纪律](PROJECT_STATE.md)

## 研究内容

PersonaLab 将稳定人格约束、结构化用户上下文、有界反馈适配与任务模式控制分离，研究角色连续性、表达适应性、记忆相关性与任务可靠性之间的关系。

## 实验结果

已完成三项 DeepSeek Flash 探索性试验，共六条多轮轨迹、32 次模型请求。

| 实验 | 主要观察 |
| --- | --- |
| E10 | G3 明确回忆窗口外语言偏好，G2 未明确回忆 |
| X09 | 两组最终算术回答均正确且未提及无关红熊猫偏好 |
| X12 | G3 明确回忆分步数学偏好，但中间轮存在一次不合时宜的偏好再提及 |

这些记录来自单模型、小样本探索性实验，不代表人群统计结论或人类受试者数据。

## 仓库导航

| 路径 | 用途 |
| --- | --- |
| [manuscript/](manuscript/) | 论文终稿及历史审计版本（[历史索引](manuscript/HISTORY.md)） |
| [personlab/](personlab/) | 原型代码、配置、任务库及测试 |
| [docs/](docs/) | 研究设计、实验审计及文献核验 |
| [experiments/](experiments/) | 实验任务与评价规范 |
| [scripts/](scripts/) | PDF 图表与排版构建 |
| [.github/workflows/](.github/workflows/) | 自动测试、实验及 PDF 构建 |

## 实验复核

- [E10 审计](docs/pilot1_deepseek_audit.md)
- [X09 审计](docs/pilot2_x09_audit.md)
- [X12 审计](docs/pilot3_x12_audit.md)
- [公式与成本审计](docs/manuscript_math_audit_v1.5.md)
- [参考文献核验](docs/reference_verification_v1.5.md)

## 使用与维护

PDF 构建不调用模型 API。实验密钥仅保存在 GitHub Actions Secret `DEEPSEEK_API_KEY` 中，不得提交到仓库。已完成的实验不重复运行作为新证据。理论推导、模拟与真实模型实验必须明确区分。

龙娘博士负责认真研究，主人负责合理审稿，以及按约定发放摸头奖励。
