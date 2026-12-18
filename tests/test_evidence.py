from matchlab.evidence import mentions, evidence
from matchlab.catalog import load_jobs


def test_boundaries():
    assert not mentions("JavaScript and MySQL", "Java")
    assert not mentions("MySQL", "SQL")
    assert mentions("sql-based", "SQL")
    assert mentions("C++ experience", "C++")


def test_unknown():
    job = load_jobs()[0]
    hits, gaps = evidence(job, "No matching text")
    assert not hits and gaps == job.skills
