import json
from matchlab.engine import engine
from matchlab.catalog import ROOT

model = engine()
cases = json.loads((ROOT / 'data/cases.json').read_text())
def sims(q):
    return [round(n,7) for _, n in sorted(model.index.scores(q).items())]
scores = {}
for case in cases:
    scores[case["resume"]] = sims(model.model.resume(case["resume"]))
    goal = case["prefs"]["goal"]
    scores[goal] = sims(model.model.encode([goal]))
vectors = model.model.encode([j.document() for j in model.jobs])
(ROOT / "docs/search.json").write_text(json.dumps({
    "jobs": [j.model_dump() for j in model.jobs], "scores": scores,
    "vectors": [[round(float(v),6) for v in row] for row in vectors]
},separators=(",",":")))
