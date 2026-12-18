from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Job(Record):
    id: str
    company: str
    title: str
    city: str
    remote: bool
    pay: int | None = Field(ge=0)
    skills: list[str]
    description: str

    def document(self):
        return " ".join([self.title, self.description, *self.skills])


class Preferences(Record):
    goal: str = Field(default="", max_length=500)
    cities: list[str] = Field(default_factory=list, max_length=12)
    exclude: list[str] = Field(default_factory=list, max_length=12)
    mode: Literal["any", "remote", "onsite"] = "any"
    minimum: int = Field(default=0, ge=0, le=10_000_000)

    @field_validator("cities", "exclude")
    @classmethod
    def clean(cls, items):
        return list(dict.fromkeys(s.strip() for s in items if s.strip()))


class Query(Record):
    resume: str = Field(min_length=2, max_length=20000)
    prefs: Preferences
    k: int = Field(default=5, ge=1, le=20)
