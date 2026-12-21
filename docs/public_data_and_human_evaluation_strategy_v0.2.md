# Public Data and Human-Evaluation Strategy v0.2

Updated: 2026-12-21

## Executive decision

The project will not depend on recruiting the owner or their acquaintances to provide a multi-participant sample. Public benchmark evidence can support external technical validation, but it cannot be relabeled as a new human-subject evaluation of DragonGirl's cuteness, warmth, or likability.

Use three separate evidence streams:

1. **BENCH** — published/public benchmark tasks and human annotations, used only for the construct each benchmark actually measures.
2. **EXP** — our own reproducible system experiments, including objective task success and controlled model comparisons.
3. **CASE** — the owner's single-user longitudinal observations, retained as a clearly labeled formative case.

Never pool these streams into one participant count or one satisfaction percentage.

## Dataset and benchmark screening

| Resource | Public evidence / scale | Human component | License / access | Decision |
|---|---|---|---|---|
| PersonaEval (COLM 2025; Hugging Face dataset) | 28,565 dialogue-role identification instances across Literary, Drama, and Expertise tracks; English and Chinese | Paper reports human role-identification accuracy of 90.8%, compared with substantially lower LLM evaluator performance | Dataset card states CC BY 4.0 | **Use as an exploratory role-identification/evaluator-calibration benchmark.** The surfaced dataset card exposes only a `train` split (with three subsets), not a held-out test split. Avoid claiming an unbiased held-out benchmark result. It does not measure subjective likability or long-horizon persona relationship quality. |
| PersonaLens (Findings ACL 2025; Hugging Face / Amazon Science) | 1,500 user profiles, 111 tasks, 20 domains | User and judge agents simulate evaluation; paper reports validation against human judgments | Dataset card and repository state CC BY-NC 4.0 | **Use only after privacy minimization and license review.** The dataset's rich profiles contain demographic attributes including age, gender, marital status, ethnicity, religion and countries of origin/residence. These are not needed for our task; do not ingest them. The dataset is CC BY-NC 4.0, so intended use and redistribution need review. Do not redistribute or adapt outside license terms. Simulated user agents are not 1,500 human participants. |
| REMP (Findings EMNLP 2026) | 160 characters, 80 long-horizon trajectories, around 60 sessions / 800 turns per trajectory | Anchor-based evaluator; benchmark is designed around event probes and dimension-specific references | Public repository exposes evaluation code and data; a clear dataset license was not verified in this screening | **Adopt its evaluation design as a methodological reference.** Do not mirror or redistribute its data until the license and source-data rights are verified. |
| Persona-Chat | Public multi-turn persona-conditioned dialogue corpus; commonly reported train/validation/test context-response counts | Human-written dialogues and candidate responses, not a direct population preference survey | A recent paper reports CC BY-NC-SA 4.0; verify upstream source and exact terms before use | **Potential supplementary baseline** for persona-conditioned dialogue behavior, not subjective cuteness. |
| HUMAINE evaluation dataset (ProlificAI) | Hugging Face card indicates approximately 257k pairwise feedback-comparison rows | Human preference comparisons | Card indicates MIT; schema includes age, ethnic group, political affiliation and other demographic fields | **Do not use in current plan.** It contains sensitive demographic fields unrelated to our research questions; avoid unnecessary processing. Reconsider only if a filtered, rights-verified, privacy-reviewed subset is justified. |
| ThinkPersona | 1,201 personas, 23,401 QRA samples, persona graphs from interview-derived materials | Structured persona knowledge and QA, not a direct user-likability panel | Hugging Face dataset page available; exact reuse terms require full card/license verification | **Optional technical benchmark candidate** for persona-grounded response consistency, not user satisfaction. |

## What counts as human data?

- Human-authored dialogue is not the same as human ratings.
- Human-annotated role labels support role-identification evaluation, not likability.
- LLM-simulated users do not count as recruited human participants.
- Published human evaluation results can be cited as prior-study evidence, but cannot be treated as raw observations collected by this project.
- Public web comments/reviews are not automatically licensed or ethically suitable for research reuse.

## Recommended benchmark mapping

| Project construct | Main evidence source | What can be claimed |
|---|---|---|
| Role/persona identification | PersonaEval | Performance on role-identification tasks; evaluator calibration against the benchmark's human reference |
| Personalization and task completion | PersonaLens, subject to CC BY-NC terms | Performance under benchmark-defined simulated profiles/tasks; not population-level user preference |
| Long-horizon persona, memory, emotion, relationship continuity | REMP protocol and permitted benchmark artifacts | Event-probe performance on benchmark-defined dimensions, subject to data-license verification |
| Persona-conditioned dialogue behavior | Persona-Chat, after license verification | Performance on its task distribution |
| DragonGirl subjective appeal/cuteness | New consented human study, if ever feasible; otherwise CASE only | No population-level claim without a valid multi-participant study |

## Practical plan without recruiting participants

1. Reproduce selected public benchmark subsets where terms permit.
2. Add benchmark-specific adapters rather than forcing all datasets into one artificial score.
3. Run G1–G4 on identical prompts and frozen model versions.
4. Evaluate objective outcomes and event-triggered consistency separately.
5. Use at least two independent LLM judges only as supplementary evaluators; calibrate against available human-labeled benchmark subsets and report judge agreement/limitations.
6. Keep the owner's ratings in a separate CASE file; do not add them to benchmark participant counts.
7. Do not claim that public benchmarks validate DragonGirl's perceived cuteness or general user acceptance.

## Human evaluation contingency

If a later paper genuinely requires fresh human ratings, options include:
- a small, ethically reviewed online study through a legitimate participant platform;
- collaboration with a lab or researcher who can conduct recruitment;
- a voluntary opt-in evaluation with informed consent and clear data handling.

The owner is not required to recruit participants personally. No platform recruitment, paid study, or collection of new personal data will be initiated without explicit approval.

## Immediate engineering priorities

- Add PersonaEval CSV adapter and exact-match scorer for role-identification only; label results exploratory because the public card exposes only a train split.
- Do not build a PersonaLens data-ingestion adapter until privacy minimization and CC BY-NC intended-use review are complete.
- Implement REMP-style event-probe scoring with our own clearly labeled tasks while license verification remains open.
- Add provenance fields: dataset name/version, license, source URL, split, sample ID, transformation script version.
- Keep benchmark results, generated model responses, and subjective case observations in separate tables.

## Sources checked

- PersonaEval dataset card: https://huggingface.co/datasets/lingfengzhou/PersonaEval
- PersonaEval paper: https://arxiv.org/abs/2508.10014
- PersonaLens paper: https://aclanthology.org/2025.findings-acl.927/
- PersonaLens dataset: https://huggingface.co/datasets/AmazonScience/PersonaLens
- PersonaLens repository: https://github.com/amazon-science/PersonaLens
- REMP paper: https://aclanthology.org/2026.findings-emnlp.602/
- REMP repository: https://github.com/DreamFragrance/REMP
- HUMAINE dataset card: https://huggingface.co/datasets/ProlificAI/humaine-evaluation-dataset
- ThinkPersona dataset card: https://huggingface.co/datasets/HuaLingzz/ThinkPersona

## Limitations of this screening

This is an initial source and license screening, not a legal opinion or a completed systematic review. Dataset-card statements and upstream terms must be rechecked before downloading, modifying, redistributing, or publishing derived artifacts. The HUMAINE viewer was not accessible during this screening; the decision is based on its surfaced dataset-card metadata and should be revisited only if a concrete, privacy-minimized use case emerges.


## Verification update (2026-12-21)

- PersonaEval's public dataset card exposes the fields `prompt`, `gt`, `option1..4`, and `option1_profile..4_profile`; it lists Drama, Expertise, and Literary subsets under a single `train` split. The adapter preserves these fields and does not generate predictions.
- PersonaEval's 90.8% figure is the paper's human role-identification accuracy, not a result produced by this repository.
- PersonaLens profiles include demographic fields such as age, gender, marital status, ethnicity, religion, and birth/residence country. They are not needed for the intended technical evaluation and should be excluded if a future privacy-reviewed use is approved.
- REMP's public GitHub root contains README/data/code but no LICENSE file was found. The data/code are therefore excluded from reuse absent explicit permission or a clear license.
- PersonaEval has no publicly surfaced held-out split in its dataset card; local evaluations must be labeled exploratory or subset-based rather than held-out test results.
