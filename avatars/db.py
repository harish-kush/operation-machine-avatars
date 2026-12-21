"""Tiny in-memory stand-in for Cosmos/Mongo. `calls` counts round trips."""

import copy
import itertools


class FakeCollection:
    def __init__(self, docs=None):
        self.docs = [dict(d) for d in (docs or [])]
        self.calls = 0
        self._ids = itertools.count(1000)

    @staticmethod
    def _match(doc, query):
        return all(doc.get(k) == v for k, v in query.items())

    def find_one(self, query):
        self.calls += 1
        for d in self.docs:
            if self._match(d, query):
                return copy.deepcopy(d)
        return None

    def find(self, query=None):
        self.calls += 1
        return [copy.deepcopy(d) for d in self.docs if self._match(d, query or {})]

    def insert_one(self, doc):
        self.calls += 1
        doc = dict(doc)
        doc["_id"] = next(self._ids)
        self.docs.append(doc)
        return doc["_id"]

    def update_one(self, query, update, upsert=False):
        self.calls += 1
        for d in self.docs:
            if self._match(d, query):
                d.update(update.get("$set", {}))
                return d["_id"]
        if upsert:
            doc = {**query, **update.get("$set", {})}
            doc["_id"] = next(self._ids)
            self.docs.append(doc)
            return doc["_id"]
        return None
