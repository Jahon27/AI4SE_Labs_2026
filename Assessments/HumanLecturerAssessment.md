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

# Week 06 Implementation
- Awarded: 3.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 0.25b
- Commentary: for source codes, it would have been better to use AST-aware chunking; when using line-based chunking, it is good to make them partly overlap, to avoid context-based information loss; nice that you enable processing even non-code files; there is a tradeoff when using whitelist of extensions - you might lose important files in a different repository, however, this also partially works as a safeguard - you know exactly what files you are processing and can set safety measurements accordingly

## Task 3
- Awarded: 1.5b
- Commentary: cool that you use code-oriented embedder (after initial attempts with non-code one); for storage, a vector database would have been more interesting over plain JSON

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 1b
- Commentary: nice that your setup worked for all test cases (after including a repair loop, an extra nice feature)

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task 2 - right, some harnesses treat skills both as skills and as slash commands; task 10 - I assume talking to ChatGPT does not consume your free student tokens? For translating/rephrasing I also recommend DeepL, cool that you try to verify AI outputs - that is the assumed future role of developers, to make informed decisions while AI performs tedious work (how will it really be, we do not know)

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b
