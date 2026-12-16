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

# Week 06 Implementation
- Awarded: 4.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI git command is the most reasonable possibility here, right

## Task 2
- Awarded: 0.5b
- Commentary: overlap between chunks nicely corrects possible context-based information loss; it would be good if AST-based approach was employed for source code files

## Task 3
- Awarded: 1.25b
- Commentary: deep dive into making your own (hash-based) vector representation is an interesting choice, but using an embedding model (even if a small one) would have been more interesting; cosine similarity is a default and usually the best at the same time, nice; for storage, it would have been more interesting to see a vector database

## Task 4
- Awarded: 0.5b
- Commentary: 

## Task 5
- Awarded: 1b
- Commentary: nice that the code generation worked quite well; appreciate the admitted post-hoc code fix

## Bonus 1
- Awarded: 1b
- Commentary: if we retrieve based on calls and callers, do we even need embeddings? but right, embeddings may supply some other files that enforce conventions or extra files like documentation and config; we may as well retrieve methods that invoke our empty methods deterministically; splitting code based on code unit boundaries is likely very good way to go; validation loop is a nice touch, but at the same time introduces complexity

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: Cool that you know your tool so well (system prompt), for task 3 - but a slash command cannot have explicit permissions, and may be difficult to use when spawning subagents; pity about kiro not specifying the model - github copilot (with free plan) has the same issue - part of the reason why we compared prompts rather than models in Week03; thanks for the feedback - I will consider expanding this week's excercise into something more extensive over several weeks for the next iteration of the course; cool that you are wary of AI agents - some code tasks I hapilly delegate to it, but for example I was unhappy with how it handled ReCaptcha on backend, so did that one by hand - picking interesting stuff and delegating the boring stuff is a good way to go; word of warning however - before LLMs, we made decisions, then spent a lot of time performing boring work based on them, them made new decisions - the boring part was nice for reflecting, rethinking, letting subconsciousness do its thing, now with LLMs we just keep making decisions, which takes toll on us - my suggestion is that sometimes you also do boring stuff, just for the sake of it; myself, I had to be actively persuaded for a year or two to actually try LLM-based tools for anything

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
