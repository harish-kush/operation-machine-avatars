"""Per-session message counter, shared by every request thread."""

import time


class SessionCounter:
    def __init__(self):
        self.counts = {}

    def incr(self, session_id):
        current = self.counts.get(session_id, 0)
        time.sleep(0.0001)  # stands in for a database round trip
        self.counts[session_id] = current + 1
        return current + 1
