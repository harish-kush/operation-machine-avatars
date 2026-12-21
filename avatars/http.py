"""Minimal HTTP stand-ins so the sandbox needs only the standard library."""

import json


class HTTPException(Exception):
    def __init__(self, status_code, detail):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


class Response:
    def __init__(self, status_code, data):
        self.status_code = status_code
        self.body = json.dumps(data)

    def json(self):
        return json.loads(self.body)
