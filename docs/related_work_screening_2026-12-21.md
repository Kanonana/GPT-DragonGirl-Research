# Related-work screening memo (2026-12-21)

Scope: conversational persona consistency, multi-turn memory, personalization quality, and over-personalization. This is a targeted screening memo, not a systematic review; search strategy and inclusion counts have not been preregistered.

## 1. Persona and role-play evaluation

**Tseng et al. (2024), “Two Tales of Persona in LLMs: A Survey of Role-Playing and Personalization.”** Findings of EMNLP 2024. DOI: 10.18653/v1/2024.findings-emnlp.969. URL: https://aclanthology.org/2024.findings-emnlp.969/  
The survey distinguishes LLM role-playing (persona assigned to the model) from LLM personalization (the model adapts to a user persona). This distinction is important for the present project: the dragon-girl profile is a system-side role specification, while remembered user preferences belong to personalization/context management. The constructs should not be conflated.

**Samuel et al. (2024), “PersonaGym: Evaluating Persona Agents and LLMs.”** arXiv:2407.18416. URL: https://arxiv.org/abs/2407.18416.  
PersonaGym frames persona-agent evaluation as dynamic, environment-relevant assessment, and introduces PersonaScore. It is a direct comparator for persona adherence evaluation. The present project should not claim novelty merely for evaluating role adherence or using multiple persona traits.

**Peng and Shang (2024), “Quantifying and Optimizing Global Faithfulness in Persona-driven Role-playing.”** NeurIPS 2024.  
This work formalizes fine-grained faithfulness to persona statements, distinguishing relevant active constraints from passive constraints. It motivates evaluating not just stylistic resemblance but whether outputs respect stable persona facts and constraints.

**Abdulhai et al. (2025), “Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning.”** NeurIPS 2025. DOI: 10.52202/085713-1766.  
The work defines prompt-to-line, line-to-line, and Q&A consistency metrics and validates them against human annotations. It demonstrates that multi-turn persona consistency is already an active, experimentally developed area. The present work must therefore specify a narrower, distinguishable contribution, likely bounded adaptation and task-reliability trade-offs rather than persona consistency alone.

## 2. Long-term memory and personalization

**Wu et al. (2025), “LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.”** ICLR 2025. URL: https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf.  
LongMemEval evaluates information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention over long dialogue histories. Its existence means a small hand-authored recall task cannot be presented as a general long-term memory benchmark. E10 should be described as a controlled mechanism probe, while any broad memory claims require an established benchmark or a substantially expanded validated task suite.

**Afzoon et al. (2024), “PersoBench: Benchmarking Personalized Response Generation in Large Language Models.”** arXiv:2410.03198. URL: https://arxiv.org/abs/2410.03198.  
PersoBench addresses personalized response generation and evaluates fluency, diversity, coherence, and personalization. It is relevant to user-profile-conditioned generation, but it does not remove the need to separate objective correctness from subjective interaction quality.

**Li et al. (2025), “A Personalized Conversational Benchmark: Towards Simulating Personalized Conversations.”** OpenReview.  
PersonaConvBench studies personalized reasoning and generation in multi-turn conversation. It is another comparator for personalization evaluation; exact venue/version and licensing should be verified before data reuse.

**Hu et al. (2026), “OP-Bench: Benchmarking Over-Personalization for Memory-Augmented Personalized Conversational Agents.”** EMNLP 2026, pp. 26770–26827. DOI: 10.18653/2026.emnlp-main.1168.  
OP-Bench formalizes over-personalization through irrelevance, repetition, and sycophancy. This is highly relevant: better memory use is not always better interaction. PersonaLab should include an explicit *relevance gate* outcome—whether stored context is used only when pertinent—rather than measuring recall alone.

## 3. Implications for the research gap

The literature already covers (a) persona adherence and consistency, (b) multi-turn persona consistency, (c) long-term memory, and (d) personalized response generation. Therefore, claims such as “first framework for consistent personalized role-play” would be indefensible.

A more precise candidate research question is:

> Under a fixed base model and a fixed persona specification, does a bounded, explicit-feedback adaptation mechanism combined with task-aware control improve perceived interaction fit without degrading professional-task correctness or increasing irrelevant use of stored user context?

This is a hypothesis, not a demonstrated contribution. The design must include:
- fixed persona constraints separated from adjustable presentation style;
- positive and negative explicit feedback, with bounded step size and no inference from ambiguous feedback;
- task switches between social/entertainment and professional requests;
- relevance/over-personalization probes;
- objective professional answer keys;
- blinded human ratings, with reliability reported;
- repeated sessions and multiple parallel task forms.

## 4. Proposed contribution candidates (must be empirically validated)

1. **A bounded adaptation architecture:** explicit feedback changes presentation variables only, while stable identity, truthfulness, safety, and task correctness constraints remain invariant.
2. **A task-sensitive evaluation protocol:** measures persona expression, feedback responsiveness, task correctness, and context relevance separately across controlled task transitions.
3. **A trade-off analysis:** tests whether adaptation improves subjective interaction fit while maintaining professional reliability and avoiding over-personalization.

The contribution should be narrowed or rejected if controlled experiments do not show a reliable benefit over simpler baselines.

## 5. Reuse and citation cautions

This memo summarizes published descriptions and abstracts. It does not assert that benchmark data/code licenses permit redistribution. Before using any dataset, verify the official dataset card, version, terms, and required attribution. Keep literature-reported results separate from results generated in this repository.
