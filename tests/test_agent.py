import pytest
from matchlab.agent import Turn, suggest
from matchlab.schema import Preferences


def fake(arguments):
    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            tool = dict(name="propose_preferences", arguments=arguments)
            return dict(choices=[dict(message=dict(tool_calls=[dict(function=tool)]))])
    return lambda *a, **kw: Response()


def test_patch(monkeypatch):
    monkeypatch.setenv("MATCHLAB_KEY", "test")
    t = Turn(prefs=Preferences(minimum=30000), message="Remote only")
    p = suggest(t, fake('{"mode":"remote"}'))
    assert p.minimum == 30000 and p.mode == "remote"
    assert t.prefs.mode == "any"
    for invalid in ['{"mode":"teleport"}','{"minimum":-1}','{"minimum":true}']:
        with pytest.raises(ValueError):
            suggest(t, fake(invalid))
