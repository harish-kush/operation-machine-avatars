"""API contract. Passes today. It MUST still pass after your Level 3 rework.

Paths, methods, status codes and response shapes are the public contract.
"""

import pytest

from avatars import gateway
from avatars.http import HTTPException
from conftest import token


def test_route_table():
    assert set(gateway.ROUTES) == {
        ("GET", "/health"), ("GET", "/v2/get-data-lead"), ("POST", "/v2/save-data-f"),
        ("POST", "/v2/add-lead"), ("GET", "/v2/fetch-lead-data"), ("GET", "/v2/usage"),
        ("POST", "/v2/chat"),
    }


def test_health(ctx):
    assert gateway.dispatch(ctx, "GET", "/health") == {"status": "ok"}


def test_unknown_route_is_404(ctx):
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "GET", "/nope")
    assert e.value.status_code == 404


def test_get_data_lead_shape(ctx):
    body = gateway.dispatch(ctx, "GET", "/v2/get-data-lead", {"user_id": "u2", "project_id": "p9"}).json()
    assert body["message_display"] == "Talk to us" and body["trigger"] is True and body["id"]


def test_add_lead_shape(ctx):
    body = gateway.dispatch(ctx, "POST", "/v2/add-lead", body={
        "user_id": "u2", "project_id": "p9", "name": "Zed", "email": "z@example.com"}).json()
    assert body["kind"] == "lead" and body["id"] and body["name"] == "Zed"


def test_chat_shape(ctx):
    body = gateway.dispatch(ctx, "POST", "/v2/chat", body={
        "user_id": "u2", "project_id": "p9", "session_id": "s9", "text": "hi"}).json()
    assert body == {"session_id": "s9", "count": 1}


def test_protected_route_without_token_is_401(ctx):
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "POST", "/v2/save-data-f", body={"user_id": "u2", "project_id": "p9"})
    assert e.value.status_code == 401


def test_other_users_token_is_403(ctx):
    from avatars import leads
    with pytest.raises(HTTPException) as e:
        leads.save_data(ctx["db"], {"user_id": "u2", "project_id": "p9"}, token("u1"))
    assert e.value.status_code == 403
