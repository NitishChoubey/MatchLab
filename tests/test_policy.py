import pytest
from matchlab.schema import Preferences
from matchlab.catalog import load_jobs
from matchlab.policy import assess


@pytest.mark.parametrize("pay,remote,blocked,unknown", [
    (30000,True,False,False), (29999,True,True,False),
    (0,True,True,False), (None,True,False,True), (40000,False,True,False)])
def test_eligibility(pay,remote,blocked,unknown):
    job = load_jobs()[0].model_copy(update=dict(remote=remote,pay=pay))
    conflicts, warnings = assess(job, Preferences(minimum=30000,cities=["Delhi"]))
    assert (bool(conflicts), bool(warnings)) == (blocked,unknown)


def test_exclude():
    assert assess(load_jobs()[0], Preferences(exclude=["BACKEND"]))[0]
