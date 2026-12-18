# Evaluation notes

Each query uses the same catalog and the same three result slots for all variants. The benchmark builds the index before timing the combined comparison. The median excludes initial model loading and network calls.

| Method | Precision@3 | NDCG@3 | Known violations |
|---|---:|---:|---:|
| Resume similarity | 0.3333 | 0.3333 | 27.78% |
| Same similarity after constraints | 0.3333 | 0.3333 | 0% |
| Constraints and intent-aware reranking | 0.7778 | 0.8464 | 0% |

Precision divides relevant results by three, including empty slots in the denominator. NDCG discounts lower ranks and gives grade 2 more credit than grade 1. Violation rate divides returned items with a conflict by returned items, with zero for empty lists. The same policy marks and removes violations, so zero checks internal consistency only.

## What failed

For the frontend-to-backend query, only J04 matched the labeled target in the personalized top three. J41 and J43 were frontend jobs. The current formula rewards transferable skills and experience even when they point toward a previous occupation. An explicit role exclusion would remove those roles, but candidates may want to keep adjacent jobs open.

A useful next experiment is a fourth arm using goal cosine alone. It would isolate the benefit of blending history with explicit intent. The current benchmark cannot attribute the improvement separately to skill matching and intent. The same small synthetic dataset informed development. Repeated words in titles and goals make matching easier.

Reproduce with `python benchmark.py`. The saved report includes every returned ID. Timing varies by machine.
