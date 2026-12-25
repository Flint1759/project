import json
import sqlite3
from contextlib import contextmanager


class Accounts:
    def __init__(self, path, new_state):
        self.new_state = new_state
        self.path = path
        with self.connect() as db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS accounts(id INTEGER PRIMARY KEY, name TEXT UNIQUE COLLATE NOCASE, password TEXT, data TEXT NOT NULL, revision INTEGER NOT NULL DEFAULT 0)"
            )

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    def find(self, name):
        with self.connect() as db:
            return db.execute("SELECT * FROM accounts WHERE name=?", (name,)).fetchone()

    def create(self, name, password):
        state = self.new_state() | {"ready": False}
        with self.connect() as db:
            return db.execute(
                "INSERT INTO accounts(name,password,data) VALUES(?,?,?)",
                (name, password, json.dumps(state)),
            ).lastrowid

    def load(self, uid):
        with self.connect() as db:
            return db.execute("SELECT * FROM accounts WHERE id=?", (uid,)).fetchone()

    def save(self, uid, data, revision):
        with self.connect() as db:
            n = db.execute(
                "UPDATE accounts SET data=?,revision=revision+1 WHERE id=? AND revision=?",
                (json.dumps(data), uid, revision),
            ).rowcount
            if not n:
                raise Conflict()


class Conflict(Exception):
    pass
