from functools import lru_cache
from .catalog import load_jobs
from .encoder import encoder
from .index import Index
from .policy import assess
from .ranking import rank_score
from .evidence import evidence


class Engine:
    def __init__(self, jobs, model):
        self.jobs = jobs
        self.model = model
        self.index = Index(model.encode([j.document() for j in jobs]))

    def compare(self, query):
        p = query.prefs
        past = self.index.scores(self.model.resume(query.resume))
        goal = self.index.scores(self.model.encode([p.goal])) if p.goal else {}
        rows = []
        for i, job in enumerate(self.jobs):
            hits, gaps = evidence(job, query.resume)
            conflicts, unknown = assess(job, p)
            coverage = len(hits) / max(len(job.skills), 1)
            score = rank_score(past[i], goal.get(i), coverage)
            rows.append(dict(job=job.model_dump(), history=past[i], intent=goal.get(i),
                             score=score, hits=hits, gaps=gaps, conflicts=conflicts, unknown=unknown))
        baseline = sorted(rows, key=lambda r: -r["history"])
        eligible = [r for r in baseline if not r["conflicts"]]
        ranked = sorted(eligible, key=lambda r: -r["score"])
        return dict(baseline=baseline[:query.k], filtered=eligible[:query.k],
                    personalized=ranked[:query.k], rejected=[r for r in rows if r["conflicts"]])


@lru_cache(maxsize=1)
def engine():
    return Engine(load_jobs(), encoder())
