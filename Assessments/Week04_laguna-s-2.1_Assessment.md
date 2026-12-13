# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a clean LangGraph StateGraph with three LLM-invoking nodes, two deterministic nodes, and a conditional feedback edge that loops refined candidates back through validation. It uses three distinct OpenAI models (gpt-5-mini, gpt-4o-mini, gpt-4.1-nano), assigns stable IDs and per-requirement provenance, and renders a single Markdown document that includes a priority scale, per-requirement explanations, and a discarded-candidates section with reasons. The output document contains 64 uniquely-identified, deduplicated requirements and 11 discarded candidates each explained. All 14 requirements (ANS1–ANS5, OS1–OS9) are met; the only cosmetic issue is that discarded candidate repr is emitted as raw Python dicts in the markdown, which the lecturer already flagged but does not break structural compliance.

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

- **ANS1** - `requirements_network.py:103` (`extract_candidates`), `requirements_network.py:126` (`refine_candidates`), `requirements_network.py:157` (`validate_candidates`) — three distinct nodes each invoke an OpenAI LLM via `_llm(...).with_structured_output(...).invoke(...)` (gpt-5-mini, gpt-4o-mini, gpt-4.1-nano respectively); the final report's node table (lines 13–19) confirms "three LLM agents."
- **ANS2** - `requirements_network.py:78` (`load_documents`) and `requirements_network.py:198` (`finalize`) — pure-Python deterministic nodes with no LLM calls; `finalize` performs regex-based deduplication and sorting, and `load_documents` only normalizes/strips text.
- **ANS3** - `requirements_network.py:189` (`route_review`) plus the conditional edge `requirements_network.py:249` (`graph.add_conditional_edges("validate_candidates", route_review, {"refine": "refine_candidates", "finalize": "finalize"})`) — validation output feeds back into refinement when not approved, bounded by `attempts >= 3`.
- **ANS4** - `requirements_network.py:116` (`_llm("gpt-5-mini")`), `requirements_network.py:149` (`_llm("gpt-4o-mini")`), `requirements_network.py:176` (`_llm("gpt-4.1-nano")`) — three different model strings from the provided list.
- **ANS5** - `requirements_network.py:235` (`build_graph`) uses `from langgraph.graph import END, START, StateGraph` and `StateGraph(GraphState)`, then `graph.compile()`; `requirements_network.py:316` invokes `build_graph().invoke(...)`; `requirements.txt:1` lists `langgraph>=0.2.0`.
- **OS1** - `requirements_network.py:278` (`render_markdown`) returns a single Markdown string written to one output file at `requirements_network.py:320` (`output.write_text(...)`); the produced `data/requirements_output.md` is one structured document with priority scale, requirements, and discarded section.
- **OS2** - `requirements_network.py:291` (`f"### REQ-{number:03d}: {req.name}"`) assigns a stable, sequential unique ID to every requirement; the output document shows REQ-001 through REQ-064, each appearing exactly once.
- **OS3** - `requirements_network.py:205`–`211` (`finalize`) performs exact deduplication on a normalized statement key (`re.sub(r"\W+", " ", candidate.statement.lower()).strip()`), merging source/evidence lists; the refinement prompt at `requirements_network.py:136` ("Merge semantic duplicates") further enforces this, and the output contains no duplicate statements.
- **OS4** - each `Candidate` has `sources: list[str]` with `Field(min_length=1)` (`requirements_network.py:33`), the refinement prompt requires citing source file names and evidence quotes (`requirements_network.py:110`), and output lines such as `requirements_output.md:15`/`**Derived from:**` list the originating files per requirement.
- **OS5** - `render_markdown` emits both `req.name` (short descriptive name, line 291) and a paragraph-long `req.explanation` (`requirements_network.py:295`, rendered as `**Explanation:**`); every requirement in the output has both.
- **OS6** - `Candidate.priority` uses the `Priority` Literal (`requirements_network.py:24`); `render_markdown` writes a "## Priority scale" section (`requirements_network.py:282`) explaining must/should/could/deferred, and each requirement line shows `**Priority:**` (`requirements_network.py:292`), matching the scale in `requirements_output.md` lines 3–8.
- **OS7** - consistency is enforced by the refinement system prompt requiring consistent "The system must/should..." language (`requirements_network.py:138`), the validator checking for contradictions (`requirements_network.py:166`), and `finalize` rejecting discarded items; output requirements use uniform `must/should` phrasing with no contradictory retained pairs.
- **OS8** - the extractor prompt directs to "Extract every actionable software requirement... Do not invent behavior" (`requirements_network.py:109`), candidates carry provenance to source files (`requirements_network.py:110`), and the validator checks for "unsupported inventions" (`requirements_network.py:167`); the report's coverage notes (`final_report.md:66`–`final_report.md:73`) summarize the full scope covered.
- **OS9** - `requirements_network.py:223`–`226` produces a `discarded` list, and `render_markdown` renders a separate "## Discarded candidates" section (`requirements_network.py:297`); the output document lists 11 discarded candidates each with a reason explaining why it was merged, subsumed, or classified as an implementation detail/clarification.
