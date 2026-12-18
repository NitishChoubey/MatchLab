import os
import httpx
from .schema import Preferences, Record
from pydantic import Field


class Turn(Record):
    prefs: Preferences
    message: str = Field(min_length=1, max_length=800)


def suggest(turn, post=httpx.post):
    key = os.getenv("MATCHLAB_KEY")
    if not key:
        raise ValueError("Set MATCHLAB_KEY to enable the optional assistant.")
    tool = {"name": "propose_preferences", "description": "Propose a complete preference snapshot",
            "parameters": Preferences.model_json_schema()}
    system = ("Use propose_preferences once. Preserve unrelated fields. goal is the desired role. "
              "minimum is monthly INR, paid only means minimum 1. cities restrict onsite work only. "
              "exclude contains literal job title fragments. mode is any, onsite or remote. "
              "Never invent restrictions. For unsupported conditional rules retain existing settings.")
    payload = dict(model=os.getenv("MATCHLAB_MODEL", "gpt-4o-mini"),
                   messages=[dict(role="system", content=system),
                             dict(role="user", content=turn.model_dump_json())],
                   tools=[dict(type="function", function=tool)],
                   tool_choice=dict(type="function", function=dict(name=tool["name"])))
    base = os.getenv("MATCHLAB_BASE", "https://api.openai.com/v1").rstrip("/")
    result = post(base + "/chat/completions", json=payload, timeout=25,
                  headers={"Authorization": "Bearer " + key})
    result.raise_for_status()
    call = result.json()["choices"][0]["message"]["tool_calls"][0]["function"]
    if call["name"] != tool["name"]:
        raise ValueError("Unexpected tool")
    import json
    patch = json.loads(call["arguments"])
    return Preferences.model_validate({**turn.prefs.model_dump(), **patch}, strict=True)
