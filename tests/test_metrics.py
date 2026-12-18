from matchlab.metrics import measure


def test_sparse_results():
    row = {"job":{"id":"A"}, "conflicts":["salary"]}
    m = measure([row], {"A":1, "B":2}, 3)
    assert m["precision"] == 1/3 and m["violation"] == 1
    assert 0 < m["ndcg"] < 1
    assert measure([],{},3)["ndcg"] == 0


def test_ideal_order():
    rows = [dict(job=dict(id=i),conflicts=[]) for i in "AB"]
    assert measure(rows, {"A":2,"B":1}, 2)["ndcg"] == 1
