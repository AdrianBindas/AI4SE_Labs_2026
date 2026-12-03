# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a Python LangGraph pipeline that extracts requirements from a mixed `.txt`/`.eml` corpus using three parallel analyst agents (functional, stakeholder, technical) backed by distinct OpenAI models, a deterministic scoring node, a feedback/rework loop, and a summary node that renders a single traceable Markdown SRS. All five ANS structural requirements are met (3+ LLM-invoking nodes, a deterministic non-AI node, a feedback loop, 3+ distinct model IDs, LangGraph) and all nine OS output requirements are present (single structured document, unique IDs, semantic deduplication, per-requirement source tracing, short name + paragraph-long statement, explained priority scale, consistency/conflict review, completeness coverage check, and a discarded-requirements blacklist) — matching the human lecturer's 5b award. The most notable strength is the rigorous source-canonicalization, per-source coverage validation, and explicit handling of discarded/unresolved items; a minor caveat is that runtime model output quality is not independently verified (only the network wiring and prompts), which is consistent with the assignment's spec-level "addressed by some element" scoring rule.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

- **ANS1** — `requirements_network.py:1042-1054` (`graph.add_node` for `functional`, `stakeholder`, `technical`, `feedback`, `summary`); each invokes the LLM via `_invoke_structured(...)` with `ChatOpenAI` + `with_structured_output` at `requirements_network.py:540-546` (analysts), `requirements_network.py:699-732` (feedback), and `requirements_network.py:812-847` (summary). Five distinct LLM-invoking nodes exceed the minimum of three.

- **ANS2** — `requirements_network.py:679-691` (`_score_node`) backed by `score_candidates(...)` at `requirements_network.py:616-676`, which is explicitly documented as "Apply an explicit, repeatable quality rubric without making LLM calls" and performs only deterministic regex/string matching, counting, and scoring.

- **ANS3** — `requirements_network.py:796-804` (`route_after_feedback`) is a conditional router that returns `summary` or `rework_{agent}`; `requirements_network.py:1060-1069` registers it via `add_conditional_edges("feedback", route_after_feedback, ...)`, and `requirements_network.py:1070-1071` adds the back edge `rework_{agent} -> score -> feedback`, forming a feedback loop where the feedback node checks analyst output and routes back to a revise/rework node.

- **ANS4** — `requirements_network.py:39-45` (`DEFAULT_MODELS`) lists three distinct model IDs for the analysts (`gpt-5-mini`, `gpt-4.1-nano`, `gpt-5.4-nano`), all present in the Task_1.md allowed list; `requirements_network.py:282-287` (`_validate_model_configuration`) enforces that the three analyst model IDs are distinct at build time.

- **ANS5** — `requirements_network.py:20` imports `END`, `START`, `StateGraph` from `langgraph.graph`; `requirements_network.py:1041` constructs `StateGraph(WorkflowState)`, `requirements_network.py:1042-1054` calls `add_node`, `requirements_network.py:1055-1069` calls `add_edge`/`add_conditional_edges`, and `requirements_network.py:1073` calls `graph.compile()`.

- **OS1** — `requirements_network.py:919-1031` (`render_markdown`) builds one Markdown document as a single `rendered_document` string, and `requirements_network.py:1104-1106` (`run_pipeline`) writes exactly one output file via `destination.write_text(rendered, encoding="utf-8")`.

- **OS2** — `requirements_network.py:977-978` assigns each requirement a unique ID (`identifier = f"{prefix}-{counters[prefix]:03d}"`, e.g. FR-001, NFR-001, CON-001) and `requirements_network.py:960-968` enforces uniqueness by raising on an exact-duplicate normalized name+statement.

- **OS3** — The Summary Agent prompt at `requirements_network.py:821` instructs "Semantically deduplicate candidates while merging all valid source references"; the Feedback Agent prompt at `requirements_network.py:709` detects "semantic duplicates"; and `render_markdown` raises on an exact duplicate at `requirements_network.py:965`.

- **OS4** — `FinalRequirement.source_documents: list[str]` (`requirements_network.py:128`) captures provenance per requirement; `requirements_network.py:995` renders `**Sources:** {sources}`; and `_canonicalize_source_ids` at `requirements_network.py:420-462` validates every cited source against the known document set, rejecting unknown references.

- **OS5** — `FinalRequirement.name` (`requirements_network.py:123`) and `statement` with `Field(min_length=120)` (`requirements_network.py:124`) enforce a short descriptive name and a paragraph-length explanation; `requirements_network.py:956-959` re-validates the paragraph-length statement at render time.

- **OS6** — `FinalRequirement.priority: Priority` (`requirements_network.py:127`) assigns a priority per requirement, rendered at `requirements_network.py:991` as `**Priority:** {requirement.priority}`; the Summary Agent prompt at `requirements_network.py:840-845` supplies the priority scale, which `render_markdown` renders as a "## Priority scale" section at `requirements_network.py:942-950`.

- **OS7** — `TASK_REQUIREMENTS` at `requirements_network.py:58-72` mandates consistent language/vocabulary and no contradictions; the Feedback Agent prompt at `requirements_network.py:707-716` detects contradictions and inconsistent terminology, and the Summary Agent prompt at `requirements_network.py:826` instructs "Use concise consistent terminology"; conflicting/unresolved decisions are surfaced in the output rather than silently resolved.

- **OS8** — The Summary Agent prompt at `requirements_network.py:820-823` instructs "Include every supported requirement"; `DocumentCoverage` at `requirements_network.py:140-146` records each source's disposition, and `requirements_network.py:903-912` validates that every source document is accounted for (raising on missing/unknown/duplicate coverage).

- **OS9** — `SummaryOutput.discarded_requirements: list[DiscardedRequirement]` (`requirements_network.py:153`) models the blacklist with `name`, `explanation`, and `source_documents` (the `DiscardedRequirement` model at `requirements_network.py:132-138`); `render_markdown` renders a dedicated "## Discarded requirements" section at `requirements_network.py:1002-1012` with explanations and source citations.
