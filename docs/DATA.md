# Data card

All 50 postings are fictional. Ten job families have five openings each. A job ID identifies the family and variant. Each family shares title and skill vocabulary. Companies, locations, work arrangements and tasks vary. No real candidate information is shipped.

Pay is monthly INR. Zero represents an explicitly unpaid role. Null means the employer has not disclosed pay. All remote roles are assumed available from any city. A missing fact is flagged for review. City restrictions apply to on-site openings. Exclusions match case-insensitive title fragments.

The twelve fictional profiles include eight transitions and four same-family searches. The relevance labels were authored for this demo independently of the scoring code. A grade of 2 is a direct match, 1 an adjacent or partial match and missing IDs count as 0. The labels are judgments, not hiring outcomes. Inspect data/cases.json alongside data/jobs.json before interpreting results.

To extend this dataset, add a unique job ID, review its relevance for every case, then run the benchmark. For a credible follow-up, freeze weights, collect independently rated, unseen examples with less title overlap, and report disagreement between reviewers.
