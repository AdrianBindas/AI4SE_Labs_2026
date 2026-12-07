Some notes beforehand - the reported token cost and time in Task 2 is also including Task 1, as it was stated we should stay in the same session.
The tokens and duration is also reported only per Task not per question as agent was unable to determine it by itself.

The costs of generating hierarchical Agents.md files are as follows:
Estimated cost:         $2.37
Total duration (API):   36m 15s
Total duration (wall):  14m 2s
Total code changes:     6486 lines added, 83 lines removed
Usage by model:
claude-haiku-5-5:       130.7k input, 504.9k output, 32.0m cache read, 1.4m cache write ($2.37)
Prompt cache (main):    25 requests · 95% of input tokens from cache

| Question | basic | rude | agents.md | agents.md+grep | Notes |
|----------| ----- | ---- | --------- | -------------- | ----- |
|    1     | 5     | 5    | 9         | 9              | The basic and rude did not manage to find a correct solution. | 
|    2     | 2     | 2    | 4         | 4              | The solutions offered by basic and rude agents were worse but neither agent managed to find a correct solution. I think. I don't know enough Spring to judge. |
|    3     | ?     | ?    | ?         | ?              | All agents recommend injection, I don't know enough Spring to judge if it would work. |
|    4     | 7     | 7    | 9         | 9              | Good enough answers from each agent, agents.md helped a bit.

Overall agents.md helps to orient coding agents, not sure if hierarchical markdowns are needed or a single one would suffice. Also it is hard to say if agents.md are even needed, when the code is not obfuscated and properly documented. Cost/performance wise, the agents.md without grep was less costly than the one with enforced grep. I was using Haiku model, so result for bigger models might have been different.