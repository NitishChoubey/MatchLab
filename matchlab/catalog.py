import json
from pathlib import Path
from .schema import Job

ROOT = Path(__file__).resolve().parents[1]


def load_jobs(path=ROOT / "data/jobs.json"):
    jobs, ids, seen = [], set(), set()
    for raw in json.loads(path.read_text(encoding="utf8")):
        job = Job(**raw)
        if job.id in ids:
            raise ValueError(f"Duplicate ID {job.id}")
        ids.add(job.id)
        key = (job.company.casefold(), job.title.casefold(), job.city.casefold(),
               job.description.casefold(), job.remote, job.pay, tuple(sorted(job.skills)))
        if key not in seen:
            jobs.append(job)
            seen.add(key)
    return jobs
