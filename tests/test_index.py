import numpy as np
from matchlab.index import Index


def test_mapping():
    index = Index(np.array([[0,1],[1,0],[-1,0]],dtype="float32"))
    assert index.scores(np.array([[1,0]],dtype="float32")) == {0:0,1:1,2:-1}
