# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: I appreciate the bold choice of OODA even if it did not work that well; maybe OODA could be an interesting agentic network topology (each letter a single agent)

## Task 2
- Awarded: 1b
- Commentary: I see two partial reports (RISEN, ICIO), but not something that would briefly compare different prompts; visualisations in Task 4; appreciated that record 67 was noticed and discussed

## Task 3
- Awarded: 1b
- Commentary: considering the cost of achieving accuracy is nice; I like breakdown to different cost metrics (tokens, time, ...) and also the composite one; plus the interpretation of results especiali for RISEN vs ICIO

## Task 4
- Awarded: 2b
- Commentary: appreciate the RISEN vs ICIO discussion; we could have seen some violin plots here

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: tests are a nice touch; the idea of different analysts performing "parallel" analysis and then to synthetize it is great; classifying the requirements and adding a semi-formal validation procedure (into the final document) is a nice touch; "Avoid reproducing incidental personal" is a cool addition for this type of task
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
- Commentary: since you provided the full record, your harness seems like an overthinker, perhaps leaving you little ground for asking questions, but you could have inquire more about each of the architectures; discussing the geography specifics feels both a little premature but at the same time it may heavily influence some decisions, so it is rather thoughtful - so I choose to praise it, just wanted to warn you about delving into details too early, e.g. I see your harness discussing Java versions - that is way too early, althought you did not prompt it to do so

## Task 2
- Awarded: 1.5b
- Commentary: the ADR is very nice and detailed; I would recommend placing the alternatives comparison earlier in the document, because the list of options and the decision are the key points of the document, the rest is already a basis for design proposal; the conversation record shows some thoughtful questions from you; maybe you could have tried questioning the decision made, if at least just for the sake of hardening the decision

## Task 3
- Awarded: 2b
- Commentary: good that the skill requires quality checks; nice that skill usage feels faster; you have a point about skill-guided generation not being as detailed - you can always try making the skill to make it more in-depth, but as you mention, the details YOU are specifically interested in will only be refined if YOU ask them - so skill in this case enables quick draft, then you are free to explore details rather than having to explain what ADR is; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on