from matchlab.memory import Memory
from matchlab.schema import Preferences


def test_retention(tmp_path):
    path = tmp_path / "test.db"
    db = Memory(path)
    for i in range(12):
        db.save(Preferences(minimum=i))
    assert [r["prefs"].minimum for r in Memory(path).read()] == list(range(11,1,-1))
    db.clear()
    assert Memory(path).read() == []
