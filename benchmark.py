import json
from statistics import mean, median
from time import perf_counter
from matchlab.catalog import ROOT
from matchlab.engine import engine
from matchlab.metrics import measure
from matchlab.schema import Query


def run():
    cases = json.loads((ROOT / "data/cases.json").read_text())
    model = engine()
    times, reports = [], []
    for case in cases:
        query = Query(resume=case["resume"], prefs=case["prefs"], k=3)
        start = perf_counter()
        result = model.compare(query)
        times.append((perf_counter()-start)*1000)
        row = {"name": case["name"]}
        for variant in ("baseline", "filtered", "personalized"):
            matches = result[variant]
            row[variant] = {**measure(matches, case["labels"], query.k),
                            "ids": [m["job"]["id"] for m in matches]}
        reports.append(row)
    summary = {v: {m: round(mean(r[v][m] for r in reports), 4)
                   for m in ("precision", "ndcg", "violation", "returned")}
               for v in ("baseline", "filtered", "personalized")}
    return dict(summary=summary, cases=reports, median_ms=round(median(times), 2))


if __name__ == "__main__":
    report = run()
    (ROOT / "data/report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report["summary"], report["median_ms"])
