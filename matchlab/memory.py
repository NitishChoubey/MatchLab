import sqlite3
from contextlib import closing
from .schema import Preferences


class Memory:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db:
            db.execute("CREATE TABLE IF NOT EXISTS history (revision INTEGER PRIMARY KEY, prefs TEXT)")

    def read(self):
        with closing(sqlite3.connect(self.path)) as db:
            return [dict(revision=i, prefs=Preferences.model_validate_json(p))
                    for i, p in db.execute("SELECT * FROM history ORDER BY revision DESC LIMIT 10")]

    def save(self, prefs):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO history(prefs) VALUES (?)", (prefs.model_dump_json(),))
            db.execute("DELETE FROM history WHERE revision <= (SELECT max(revision)-10 FROM history)")

    def clear(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DELETE FROM history")
