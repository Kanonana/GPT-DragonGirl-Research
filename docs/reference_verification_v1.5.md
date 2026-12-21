# DragonGirl Science v1.5：参考文献元数据核验表

核验日期：2026-12-21  
核验对象：`manuscript/DragonGirl_Science_v1.5.md`  
核验范围：题名、作者、出版载体、年份、页码及 DOI/官方落地页。  
**边界：** 本表完成的是题录元数据核验，不等于已逐页核对每一处正文论断是否由所引文献直接支持。该项仍列为投稿前最后人工核验工作。

| 编号 | 文献 | 元数据结论 | 官方/权威核验入口 | 正文使用范围 |
|---|---|---|---|---|
| [1] | Tseng et al. (2024), *Two Tales of Persona in LLMs* | Findings EMNLP 2024，16612–16631，DOI 正确 | https://aclanthology.org/2024.findings-emnlp.969/ | 区分 role-playing 与 personalization |
| [2] | Samuel et al. (2025), *PersonaGym* | Findings EMNLP 2025，6999–7022，DOI 正确 | https://aclanthology.org/2025.findings-emnlp.368/ | 动态 persona-agent 评价 |
| [3] | Wu et al. (2025), *LongMemEval* | ICLR 2025，官方会议记录可核 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html | 长期对话记忆能力维度 |
| [4] | Hu et al. (2026), *OP-Bench* | EMNLP 2026，26770–26827，DOI 正确 | https://aclanthology.org/2026.emnlp-main.1168/ | 无关、重复、迎合三类过度个性化 |
| [5] | Peng & Shang (2024), *Quantifying and Optimizing Global Faithfulness in Persona-driven Role-playing* | NeurIPS 2024，27556–27583，DOI 正确 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/309cadc33589efca4018a490c07db263-Abstract-Conference.html | 主动/被动 persona 约束与忠实度 |
| [6] | Abdulhai et al. (2025), *Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning* | NeurIPS 2025，正式会议记录及 DOI 可核 | https://papers.neurips.cc/paper_files/paper/2025/hash/4c91443877f8388d8190c938ac5a4d4d-Abstract-Conference.html | 多轮 persona 一致性 |
| [7] | Afzoon et al. (2026), *PersoBench* | IEEE TAI 7(10)，5587–5596，DOI 正确；2026年4月30日在线出版 | https://ieeexplore.ieee.org/abstract/document/11503172 | 个性化响应生成评价维度 |
| [8] | Åström & Murray (2008), *Feedback Systems* | Princeton University Press，2008，DOI 正确 | https://doi.org/10.1515/9781400828739 | 反馈控制、稳定性与鲁棒性背景 |
| [9] | Shannon (1948), *A Mathematical Theory of Communication* | Bell System Technical Journal 27(3):379–423 与 27(4):623–656；已分别补入两部分 DOI | https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1948.tb01338.x ; https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1948.tb00917.x | Shannon 熵与信息论基础 |
| [10] | Tishby, Pereira & Bialek (1999), *The Information Bottleneck Method* | 第37届 Allerton Conference 论文，368–377；题名、作者、年份与页码可核 | https://mlanthology.org/misc/1999/tishby1999misc-information/ | 信息瓶颈目标的理论来源 |

## 需要保留的引用纪律

1. [1]–[7] 是领域研究背景，不意味着 PersonaLab 已达到这些论文的任务规模、评价设计或实证强度。
2. [8]–[10] 提供数学工具，不证明角色状态、可爱性或记忆行为在语言模型中具有对应的物理机制。
3. 本文将理论模型作为作者提出的抽象框架；参数示例不能被引用为外部文献实测值。
4. 正式提交前，应按正文每一个引用位置检查原文相应段落/页码，特别是涉及具体评价指标、实验结论或方法细节的句子。
