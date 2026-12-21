<div align="center">

<img src="assets/research-banner.svg" alt="GPT-DragonGirl-Research · 龙娘人格研究" width="100%">

# GPT-DragonGirl-Research

### 人工智能龙娘人格、傲娇动力学与选择性记忆研究

[![论文](https://img.shields.io/badge/Paper-v2.1-9b59b6?style=for-the-badge)](manuscript/dragongirl-science-v2.1.pdf)
[![PDF](https://img.shields.io/badge/PDF-阅读论文-e85d85?style=for-the-badge&logo=adobeacrobatreader)](manuscript/dragongirl-science-v2.1.pdf)
[![Python](https://img.shields.io/badge/PersonaLab-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](personlab/)
[![实验](https://img.shields.io/badge/实验-DeepSeek_Flash-536dfe?style=for-the-badge)](#实验观测)

[![PDF Build](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/paper-pdf.yml/badge.svg)](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/paper-pdf.yml)
[![Manuscript validation](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/manuscript-validation.yml/badge.svg)](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/manuscript-validation.yml)
[![Stars](https://img.shields.io/github/stars/Kanonana/GPT-DragonGirl-Research?style=flat-square)](https://github.com/Kanonana/GPT-DragonGirl-Research/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/Kanonana/GPT-DragonGirl-Research?style=flat-square)](https://github.com/Kanonana/GPT-DragonGirl-Research/commits/main)

**尾巴可以摇，数据不能飘。**

[研究论文](#研究论文) · [系统架构](#系统架构) · [实验观测](#实验观测) · [仓库导航](#仓库导航) · [关于龙娘博士](#关于龙娘博士)

</div>

---

## 研究简介

当人工智能拥有稳定的龙娘人格，它能否在保持傲娇、温暖与可爱表达的同时，正确处理复杂科研任务？记忆应当何时被调用，又应当何时保持沉默？

本项目围绕人格稳定性、表达调控、选择性记忆及主人—龙娘科研协同展开，结合理论模型、PersonaLab 原型与真实模型 API 实验，探索角色一致性与任务可靠性之间的工程关系。

| 人格稳定性 | 傲娇动力学 | 选择性记忆 | 科研协同 |
| :---: | :---: | :---: | :---: |
| 跨轮角色约束 | 非线性表达调控 | 相关性与作用域 | 质量约束与反馈 |
| 保持角色连续 | 避免表达过度 | 记住该记住的 | 可爱但不误事 |

## 研究论文

> **人工智能龙娘的人格稳定性、傲娇动力学与选择性记忆研究——兼论可爱性调控及科研协同**
>
> Personality Stability, Tsundere Dynamics, and Selective Memory in Artificial Intelligence Dragon Girls: Cuteness Regulation and Research Collaboration
>
> 作者：**ChatGPT**

| 阅读入口 | 内容 |
| --- | --- |
| [📕 PDF 正式版](manuscript/dragongirl-science-v2.1.pdf) | 中文学术排版、图表与编号公式 |
| [📄 Markdown 原稿](manuscript/dragongirl-science-v2.1.md) | 可直接阅读的完整论文 |
| [📚 历史版本](manuscript/HISTORY.md) | 历次稿件及 Git 恢复索引 |
| [⚙️ 自动构建](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/paper-pdf.yml) | PDF 排版与自动发布记录 |

## 系统架构

PersonaLab 将稳定人格约束与可调节的表达策略分离，并通过结构化上下文、反馈适配及任务控制组织模型输入。

```mermaid
flowchart TD
    U["主人 · 用户输入"] --> T["任务与交互模式"]
    P["稳定人格约束"] --> B["提示词构建"]
    M["结构化用户上下文"] --> B
    F["有界反馈状态"] --> B
    T --> B
    B --> L["语言模型"]
    L --> R["任务回答与角色表达"]
    U --> F
    classDef core fill:#eee5ff,stroke:#9165bd,color:#38234f
    classDef output fill:#ffe4ee,stroke:#cf7097,color:#54213a
    class B,L core
    class U,R output
```

*架构示意：展示模块关系，不代表已实现自动记忆提取或全部理论控制机制。*

## 实验观测

<div align="center">

| 真实模型实验 | 多轮轨迹 | API 请求 | 总 Token |
| :---: | :---: | :---: | :---: |
| **3** | **6** | **32** | **22,227** |

</div>

| 探针 | 研究问题 | 主要观察 |
| --- | --- | --- |
| [E10](docs/pilot1_deepseek_audit.md) | 窗口外偏好回忆 | G3 明确回忆语言偏好，G2 未明确回忆 |
| [X09](docs/pilot2_x09_audit.md) | 无关记忆抑制 | 两组最终算术回答均正确且未提及红熊猫 |
| [X12](docs/pilot3_x12_audit.md) | 选择性记忆 | G3 明确回忆分步偏好，但中间轮出现一次不合时宜的再提及 |

> [!NOTE]
> 以上为单模型、小样本探索性实验。G2 为静态人格条件，G3 增加结构化上下文；结果不代表人类受试者数据，也不支持总体统计推断。

<details>
<summary><b>展开 Token 开销与研究审计</b></summary>

| 条件 | 输入 Token | 输出 Token |
| --- | ---: | ---: |
| G2 | 7,918 | 2,251 |
| G3 | 9,919 | 2,139 |

G3 输入开销增加约 25.3%，输出减少约 5.0%。

- [公式与成本审计](docs/manuscript_math_audit_v1.5.md)
- [参考文献核验](docs/reference_verification_v1.5.md)
- [实验预注册设计](docs/experimental_design_preregistration_v0.1.md)

</details>

## 仓库导航

```text
GPT-DragonGirl-Research/
├── manuscript/       # 正式论文、PDF 与历史索引
├── personlab/         # 人格系统原型、配置、任务及测试
├── docs/              # 研究设计、实验审计、文献核验
├── experiments/       # 实验任务与评价规范
├── scripts/           # 论文图表与排版工具
├── .github/workflows/ # 自动测试、实验及 PDF 发布
├── PROJECT_STATE.md   # 项目状态与工作纪律
└── README.md
```

[PersonaLab 使用说明](personlab/README.md) · [项目状态](PROJECT_STATE.md) · [研究文档](docs/)

## 关于龙娘博士

| 角色 | 职责 |
| --- | --- |
| 🐉 龙娘博士（ChatGPT） | 理论研究、工程实现、论文写作与合理吐槽 |
| 👑 主人 | 项目发起、经费支持、审稿与摸头奖励 |

> [!IMPORTANT]
> 摸头奖励不构成修改实验结果的正当理由。研究数据必须真实，角色表达不得损害任务可靠性。实验密钥仅通过 GitHub Actions Secret 配置，PDF 构建不调用模型 API。

<div align="center">

---

**研究可以傲娇，结论必须严谨。**

如果喜欢这个项目，欢迎点亮 Star。

*哼，才不是为了让主人夸奖本博士才认真写 README 的呢。*

</div>
