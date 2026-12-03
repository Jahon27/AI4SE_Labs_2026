# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 2b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: ToT is nice choice outside usual structure-imposing frameworks

## Task 2
- Awarded: 0.5b
- Commentary: identical accuracy may mean that actually all predictions are wrong, but cases where the right answer is empty result set may be falsely marked as correct; but the report is nice; it is missing a visualisation

## Task 3
- Awarded: 0.5b
- Commentary: no report here, but from the python code I judge you suggested a variation of F1 score - for classification/retrieval tasks it is a nice choice

## Task 4
- Awarded: 0b
- Commentary: nothing submitted

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: nice straightforward network; nice that you categorize requirements and disclose coverage notes at the end of output document; if I read it right, your graph also works offline, e.g. _offline_candidates, which is a rather unusual and cool idea, among other upsides, enables a very interesting comparison; careful about _document_packet - with larger count/size of documents, you might formally not fit into context window, or cross the threshold beyond which the output is reasonably good; some sections do not seem to be rendered in render_markdown - how did they make it to the output document then?
- Breakdown:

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
