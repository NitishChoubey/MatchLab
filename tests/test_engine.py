import numpy as np
from matchlab.engine import Engine
from matchlab.catalog import load_jobs
from matchlab.schema import Query


class Model:
    def encode(self,texts):
        return np.array([[0,1]] if len(texts)==1 else [[1,0],[0,1]],dtype="float32")

    def resume(self,text):
        return np.array([[1,0]],dtype="float32")


def test_rerank():
    model = Engine(load_jobs()[:2], Model())
    result = model.compare(Query(resume="Python",prefs={"goal":"AI"}))
    assert result["baseline"][0]["job"]["id"] == "J00"
    assert result["personalized"][0]["job"]["id"] == "J01"
    result = model.compare(Query(resume="Python",prefs={"minimum":90000}))
    assert result["personalized"] == [] and len(result["rejected"]) == 2
