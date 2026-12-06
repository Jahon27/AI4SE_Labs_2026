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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: you nicely explore the architectures from perspective of concrete potential problems you consider important, nice

## Task 2
- Awarded: 1.5b
- Commentary: nice revision record; I second your choice of mermaid over ASCII; also good point about repetition - LLM-generated texts tend to be that way and users are often too lazy to tackle it, so nice; the ADR is nicely structured and detailed; the comparison table is very nice, and great that you have an explicit rationale

## Task 3
- Awarded: 2b
- Commentary: you are right that the user interaction cannot be replaced by skill in this instance, as many decisions need to be carried out by human; what the skill should do is reduce the need for typing complex prompts and potentially require less human interactions to complete the task at same quality (you have pioneered the task once in a long session, performing it again should cost you less); of course if the task is centered around conversation, you will still need to talk to the LLM; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on