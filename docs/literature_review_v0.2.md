# Literature Review Update v0.2

**Scope:** Persona consistency, long-horizon role-playing, personalization in task-oriented dialogue, and task/persona trade-offs.

This note is based on publisher/ACL Anthology/NeurIPS proceedings records checked on 2026-12-21. It is a focused narrative update, not a systematic review. Full-text methods and limitations still require extraction before manuscript claims are finalized.

## 1. Multi-turn persona consistency

Abdulhai et al. (NeurIPS 2025) define prompt-to-line, line-to-line, and Q&A consistency metrics for persona drift and validate them against human annotations. Their work applies multi-turn reinforcement learning to improve consistency. This establishes that persona drift and multi-turn evaluation are already active research topics. Our study should not claim novelty in merely measuring multi-turn consistency.

Official record: https://papers.neurips.cc/paper_files/paper/2025/hash/4c91443877f8388d8190c938ac5a4d4d-Abstract-Conference.html  
DOI: 10.52202/085713-1766

## 2. Long-horizon role-playing evaluation

Yu et al. (Findings of EMNLP 2026) introduce REMP and REMP-EVAL, with event probes for persona consistency, emotional consistency, memory integrity, and relational continuity. The release describes 160 characters and 80 dialogue trajectories, averaging approximately 60 sessions and 800 turns. Their results identify memory integrity and emotional consistency as important bottlenecks.

Implication: our task set should contain event-triggered probes and test memory/relationship continuity, not only isolated prompt-response pairs.

Official record: https://aclanthology.org/2026.findings-emnlp.602/  
DOI: 10.18653/2026.findings-emnlp.602

## 3. Dynamic persona coherence

Qi et al. (ACL 2026) distinguish stable identity-layer traits from adaptive-layer appropriateness and propose a closed-loop framework for dynamic persona coherence. This directly overlaps with a broad claim that feedback adaptation plus persona stability is novel.

Implication: our potential contribution must be narrowed to a transparent, task-aware HCI evaluation and implementation comparison, not a generic dynamic-persona architecture.

Official record: https://aclanthology.org/2026.acl-long.1336/  
DOI: 10.18653/v1/2026.acl-long.1336

## 4. Persona fidelity, instruction following, and safety

Luz de Araujo et al. (EACL 2026) evaluate persona-assigned models in dialogues exceeding 100 rounds and examine persona fidelity, instruction following, and safety. They report degradation in persona fidelity over dialogue length, especially in goal-oriented conversations, and discuss a trade-off between fidelity and instruction following.

Implication: professional-task correctness and safety must be treated as independent outcomes, not folded into a single persona score.

Official record: https://aclanthology.org/2026.eacl-long.246/  
DOI: 10.18653/v1/2026.eacl-long.246

## 5. Personalization in task-oriented assistants

Zhao et al. (Findings of ACL 2025) introduce PersonaLens, a benchmark with diverse user profiles, preferences, and interaction histories. It uses task-oriented dialogues and evaluates personalization, response quality, and task success.

Implication: our experiment should include task-oriented tasks and preference constraints, while avoiding claims that task-oriented personalization itself is new.

Official record: https://aclanthology.org/2025.findings-acl.927/  
DOI: 10.18653/v1/2025.findings-acl.927

## 6. Revised research gap

The broad components—persona consistency, long-horizon drift, dynamic persona coherence, safety/instruction trade-offs, and task-oriented personalization—have all been studied. The defensible remaining project is an applied, reproducible HCI study of a clearly specified persona-conditioned assistant across entertainment and professional task strata, comparing static persona prompting, structured context, and bounded feedback/task-aware control using separate objective and subjective outcomes.

This is a candidate contribution, not a confirmed novelty claim. A full systematic search and direct comparison with REMP, Dynamic Persona Coherence, Persistent Personas, PersonaLens, and NeurIPS 2025 are required before manuscript submission.

## Bibliographic records

- Abdulhai, M., Cheng, R., Clay, D., Althoff, T., Levine, S., & Jaques, N. (2025). Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning. NeurIPS 2025. DOI: 10.52202/085713-1766.
- Yu, Q., Dan, Y., Bai, Q., Chen, Q., Zhou, J., & He, L. (2026). REMP: A Structured Event-Probing Benchmark for Long-Horizon Role-Playing Dialogue. Findings of EMNLP 2026, 12702–12722. DOI: 10.18653/2026.findings-emnlp.602.
- Qi, Y., Zhang, X., Zeng, R., Liu, M., Zhou, Z., Miao, D., Yan, B., & Guan, Z. (2026). Beyond Static Persona Consistency: Dynamic Persona Coherence in LLM Role-Playing. ACL 2026, 28942–28956. DOI: 10.18653/v1/2026.acl-long.1336.
- Luz de Araujo, P. H., Hedderich, M. A., Modarressi, A., Schuetze, H., & Roth, B. (2026). Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions. EACL 2026, 5329–5359. DOI: 10.18653/v1/2026.eacl-long.246.
- Zhao, Z., Vania, C., Kayal, S., Khan, N., Cohen, S. B., & Yilmaz, E. (2025). PersonaLens: A Benchmark for Personalization Evaluation in Conversational AI Assistants. Findings of ACL 2025, 18023–18055. DOI: 10.18653/v1/2025.findings-acl.927.
