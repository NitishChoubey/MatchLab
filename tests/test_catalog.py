import json
import pytest
from matchlab.catalog import load_jobs


def test_duplicates(tmp_path):
    p = tmp_path / "feed.json"
    j = load_jobs()[0].model_dump()
    p.write_text(json.dumps([j, dict(j,id="new")]))
    assert len(load_jobs(p)) == 1
    p.write_text(json.dumps([j,j]))
    with pytest.raises(ValueError):
        load_jobs(p)
