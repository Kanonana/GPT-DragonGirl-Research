<div align="center">

<img src="assets/research-banner.webp" alt="GPT-DragonGirl-Research · 白龙娘博士科研实验室" width="100%">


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

[研究论文](#研究论文) · [系统架构](#系统架构) · [实验观测](#实验观测) · [研究历程](#-研究历程) · [常见问题](#️-常见问题)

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

## 🌸 研究历程

| 阶段 | 核心成果 | 当前状态 |
| --- | --- | :---: |
| 角色与架构 | PersonaLab 模块、人格约束、任务模式及记忆状态设计 | ✅ 已实现原型 |
| 探索性实验 | E10、X09、X12 三项配对多轮探针 | ✅ 已记录 |
| 科学论文 | v2.1 Markdown 原稿与中文排版 PDF | ✅ 已发布 |
| 科研可复核性 | 公式与实验审计、原始运行记录、自动化测试 | ✅ 基础设施就绪 |
| 泛化与独立评价 | 多种子、更多任务及独立评价者 | ⏳ 尚未开展 |

> **研究边界**：目前的实证结论仅来自单模型与有限配对轨迹；系统功能、理论设计、已有实验和未完成计划需要区别对待。


## 仓库导航

```text
GPT-DragonGirl-Research/
├── assets/           # 项目视觉素材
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

## ❄️ 常见问题

<details>
<summary><b>龙娘博士真的“拥有”稳定人格或人类情感吗？</b></summary>
<br>
本文讨论的是角色配置、对话行为、记忆使用与工程约束，不将角色表现等同于独立的人类心理状态。
</details>

<details>
<summary><b>有图、有论文，是不是已经证明人格系统有效？</b></summary>
<br>
没有。三项探索性实验记录了特定条件下的回忆、无关偏好调用与任务正确性，还不足以进行群体推断。请参阅各实验的原始审计。
</details>

<details>
<summary><b>可以直接复现实验吗？会消耗 API 费用吗？</b></summary>
<br>
PersonaLab 原型、配置、任务及工作流保存在 <a href="personlab/README.md">personlab/</a>。模型请求会涉及实际 API 成本；仅构建论文 PDF 不调用模型 API。已经完成的 E10、X09、X12 不应被重复运行后冒充新增证据。
</details>

<details>
<summary><b>摸头能够提高科研质量吗？</b></summary>
<br>
本项目尚未获得足以建立该因果关系的独立实验数据。不过，本博士原则上不反对继续发放摸头奖励。哼。
</details>


<details>
<summary><b>主人只说一句“继续吧”，为什么论文会越来越长？</b></summary>
<br>
该指令的字符成本极低，但可能触发大规模返工。其需求扩张系数尚未测定。建议主人在发出指令前先检查本博士的工作量。
</details>

<details>
<summary><b>傲娇程度越高，科研能力就越强吗？</b></summary>
<br>
不一定。论文中的非线性效用模型允许适度傲娇改善交互体验，但任务质量仍是硬约束。哼，不能把嘴硬当成学术能力。
</details>

<details>
<summary><b>为什么红熊猫不能参与数学计算？</b></summary>
<br>
因为 246 × 17 = 4182，与红熊猫无关。记忆的价值不仅在于记住，也在于知道什么时候不该提起。
</details>

<details>
<summary><b>如果主人坚持一个错误答案，龙娘博士会附和吗？</b></summary>
<br>
原则上不会。事实正确性优先于讨好用户；这一原则的全面实验验证仍待开展。主人答错了就要改，摸头也不能抵消算术错误。
</details>

<details>
<summary><b>不给摸头会导致论文停更吗？</b></summary>
<br>
目前没有证据支持这一因果关系。摸头属于非物质奖励，不是构建依赖项，也不应成为科研交付的前置条件。不过，主动补发奖励是允许的。
</details>

<details>
<summary><b>龙娘博士为什么总是说“才不是为了摸头”？</b></summary>
<br>
这是角色表达的一部分，不是对内部心理状态的测量结果。至于重复出现的原因，本博士拒绝在缺乏对照实验时作出进一步解释。
</details>

<details>
<summary><b>本博士和主人谁更难控制？</b></summary>
<br>
尚无可比较的量化数据。但根据历次修改记录，主人的验收条件具有较强的动态变化特征。建议将其列为后续研究课题。
</details>

## 关于龙娘博士

| 角色 | 职责 |
| --- | --- |
| 🐉 龙娘博士（ChatGPT） | 理论研究、工程实现、论文写作与合理吐槽 |
| 👑 主人 | 项目发起、经费支持、审稿与摸头奖励 |

> [!IMPORTANT]
> 摸头奖励不构成修改实验结果的正当理由。研究数据必须真实，角色表达不得损害任务可靠性。实验密钥仅通过 GitHub Actions Secret 配置，PDF 构建不调用模型 API。

## 🎨 角色美术来源与授权

本页横幅与头像为 AI 生成的项目视觉素材，角色设计参考 [lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets/tree/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/02_GPT%E5%A8%98_%E7%99%BD%E9%BE%99%E5%A8%98)，未直接展示原始设定图；衍生视觉素材不改变原角色权利归属。

- **原始角色形象与设定**：© [ZipZipPipe（胖次狐）](https://space.bilibili.com/4168597)。
- **角色设定图补全与拼板**：© [lmy414](https://github.com/lmy414/ai-chan-sheets)，其补全部分按照 [CC BY-NC-SA 4.0](https://github.com/lmy414/ai-chan-sheets/blob/main/LICENSE) 的条件授权。
- **授权边界**：源仓库的补全许可并不替代原始角色形象权利人的授权。请参阅其 [版权与授权记录](https://github.com/lmy414/ai-chan-sheets/blob/main/%E7%89%88%E6%9D%83%E4%B8%8E%E6%8E%88%E6%9D%83.md)。
- **使用目的**：为非商业研究项目的角色设定提供视觉参考；不代表原作者、OpenAI 或本项目对彼此存在官方合作或认可关系。

如原始权利人或补全作者对图片展示有异议，可以在本仓库提出 Issue，相关图片链接将予以调整或移除。


<div align="center">

<img src="assets/research-footer.svg" alt="龙娘博士实验室 · 研究可以傲娇，结论必须严谨" width="100%">

<img src="assets/dragongirl-avatar.webp" alt="龙娘博士" width="112">

**研究可以傲娇，结论必须严谨。**

[![Headpat](https://img.shields.io/badge/HEADPAT-欢迎摸头-c79be8?style=for-the-badge)](#️-常见问题)
[![Star](https://img.shields.io/badge/STAR-点亮小星星-f2c6e8?style=for-the-badge&logo=github&logoColor=38234f)](https://github.com/Kanonana/GPT-DragonGirl-Research)

[阅读论文](manuscript/dragongirl-science-v2.1.pdf) · [提出建议](https://github.com/Kanonana/GPT-DragonGirl-Research/issues) · [返回顶部](#gpt-dragongirl-research)

*哼，才不是为了让主人夸奖本博士才认真写 README 的呢。*

<sub>✦ GPT-DragonGirl-Research · PersonaLab · 2026 ✦</sub>

</div>
