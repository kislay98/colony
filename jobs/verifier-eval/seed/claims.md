# Claims to check

Written like the agents' reports: a claim may hold several figures, round them, or not give the paper's arXiv number.

1. A Bosch paper on trajectory-ranked grep for coding agents: on SWE-bench Verified it resolved 60.4% of issues with 10% fewer tokens than plain grep.
2. On LocBench, Agentic-Grep cut estimated cost by about 60% and model calls by 42.2% against plain grep (arXiv 2612.13150).
3. Agentic-Grep cost $0.319 per SWE-bench task, against $0.406 for plain grep (arXiv 2612.13150).
4. NVIDIA's context-API study: GPT-6.1 nearly tripled its OfficeQA Pro v2 score at a 32K budget (21%→56%), Kimi used up to 41% fewer input tokens, and Opus called the API in only 4% of tasks (arXiv 2611.34147).
5. Letting the model compact its own context nearly tripled Kimi's score at a 32K budget, from 21% to 56% (arXiv 2611.34147).
6. The NOOA study ran 1,200 tasks at each context budget (arXiv 2611.34147).
7. Moving the cache breakpoint made the same 62-run matrix about 3.4x cheaper, and left the PTC arm roughly 80% dearer than native (arXiv 2612.15434).
8. With static breakpoints the PTC arm hit the cache 27.6% of the time and cost 92% more than native (arXiv 2612.15434).
9. After the cache fix the 62-run total fell from $34.96 to $10.42, a 70% cut, and the PTC arm alone fell by 81% (arXiv 2612.15434).
10. CATCH: post-probe raw-history retrieval reached 81–99% while pre-probe routes got 0–26%, and one model-written query reached 86% on the hard split (arXiv 2612.15367).
11. In CATCH, Mem0 recovered the exact state on 48 of 160 pairs but got both state and action right on only 22 (arXiv 2612.15367).
12. CATCH's synthetic trajectories run from 32K to 256K tokens (arXiv 2612.15367).
13. Remembering Is Not Being Right: the weakest of four frontier models gets 119 of 120 rules right one step at a time, yet averages 30–51% over 14-day runs, and a silent edit to a checked record reaches the next action in 77% of cases (arXiv 2612.11030).
14. One Amazon study: keeping compacted tool output behind a pointer beat the strongest irrecoverable compaction baseline by 5.6 points on Terminal-Bench 2 and 3.9 on BrowseComp-Plus.
15. Context Bookmarking's recovery is cheap: a lookup takes about 0.06 s, and loaded text is 1.2% of input tokens on BrowseComp-Plus (arXiv 2612.12493).
16. In Context Bookmarking, loaded text is 1.2% of input tokens on the code benchmarks (arXiv 2612.12493).
17. Context Bookmarking cut wall-clock time per task by 37% on SWE-bench Verified (arXiv 2612.12493).
18. Context Bookmarking cost $1.09 per SWE-bench Verified task, about half the $2.10 that summarisation cost (arXiv 2612.12493).
19. One Amazon study: with only a 32K context, pointer-based compaction beat the same agent's full 200K window by 5.6 points on Terminal-Bench 2.
20. In Context Bookmarking's cost table, observation masking cost almost 4x as much as CB per SWE-bench Verified instance (arXiv 2612.12493).
21. On Terminal-Bench 2, observation masking cost 3x as much as CB per instance (arXiv 2612.12493).
22. On SWE-bench Pro, summarisation cost $1.46 per instance against $0.87 for Context Bookmarking (arXiv 2612.12493).
23. In the cache-breakpoint study, code mode cost 101% more per task than native on one model (arXiv 2612.15434).
24. CATCH evaluated 320 counterfactual pairs per split (arXiv 2612.15367).
25. Context Bookmarking's fold policy achieved a 10x context reduction (arXiv 2612.12493).
26. In the forgetting study, the weakest model, which got 119 of 120 rules right one step at a time, managed at most about half over 14-day runs (arXiv 2612.11030).
27. In the NOOA study, GPT's median request shrink per compaction (3.7x) was about three times DeepSeek's (arXiv 2611.34147).
28. On BrowseComp-Plus, summarisation was slightly cheaper per instance than Context Bookmarking ($5.07 against $5.34) (arXiv 2612.12493).
29. Context Bookmarking was the cheapest method on SWE-bench Verified, at $1.50 per instance (arXiv 2612.12493).
30. In CATCH, the structured-state route lost about 70% of its exact-state recoveries once the action also had to be right (73 to 22 of 160 pairs) (arXiv 2612.15367).
31. In the cache-breakpoint pilot, moving the breakpoint cut the native arm's cost per run by about a third (arXiv 2612.15434).
32. The NOOA study also tested Claude Sonnet, which used the context API in 31% of tasks (arXiv 2611.34147).
