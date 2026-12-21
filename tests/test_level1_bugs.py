"""Level 1 - one visible test per bug. Test names carry the bug number (bugNN).

A green visible test is necessary but NOT sufficient: the evaluators also run
hidden tests. Fix the real cause, not just the assertion.
"""

import threading

import pytest

from avatars import gateway
from avatars.envfile import parse_env
from avatars.http import HTTPException
from avatars.tokens import count_tokens
from conftest import token


def test_bug01_missing_config_is_404_not_500(ctx):
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "GET", "/v2/get-data-lead", {"user_id": "u1", "project_id": "p4"})
    assert e.value.status_code == 404


def test_bug02_saving_a_form_returns_200(ctx):
    from avatars import leads
    resp = leads.save_data(
        ctx["db"], {"user_id": "u1", "project_id": "p5", "message_display": "Hi"}, token("u1"))
    assert resp.status_code == 200
    assert isinstance(resp.json()["updated_at"], str)


def test_bug03_config_is_not_confused_with_a_lead_record(ctx):
    resp = gateway.dispatch(ctx, "GET", "/v2/get-data-lead", {"user_id": "u1", "project_id": "p1"})
    body = resp.json()
    assert body["message_display"] == "Leave your details"
    assert "email" not in body


def test_bug04_soft_deleted_config_is_404(ctx):
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "GET", "/v2/get-data-lead", {"user_id": "u1", "project_id": "p2"})
    assert e.value.status_code == 404


def test_bug04_boss_deleted_config_with_live_lead_is_404(ctx):
    """Boss: fixing bug 03 alone makes bug 04 look fixed on p2 but not here."""
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "GET", "/v2/get-data-lead", {"user_id": "u1", "project_id": "p3"})
    assert e.value.status_code == 404


def test_bug05_lead_list_needs_a_token(ctx):
    with pytest.raises(HTTPException) as e:
        gateway.dispatch(ctx, "GET", "/v2/fetch-lead-data", {"user_id": "u1", "project_id": "p1"})
    assert e.value.status_code == 401


def test_bug06_env_file_with_windows_line_endings():
    assert parse_env('A=1\r\nB="x y"\r\n# c\r\n\r\nC=3\r\n') == {"A": "1", "B": "x y", "C": "3"}


def test_bug07_token_count_includes_the_last_message(ctx):
    assert count_tokens(["hello world"]) == 3
    resp = gateway.dispatch(ctx, "GET", "/v2/usage", {"user_id": "u1"}, headers=token("u1"))
    assert [p["tokens"] for p in resp.json()["projects"]] == [14, 12, 2]


def test_bug08_usage_does_not_query_per_project(ctx):
    from avatars import usage
    resp = usage.user_usage(ctx["db"], "u1", token("u1"))
    assert [p["messages"] for p in resp.json()["projects"]] == [3, 2, 1]
    assert ctx["db"]["projects"].calls + ctx["db"]["messages"].calls <= 2


def test_bug09_session_counter_loses_no_updates(ctx):
    def work():
        for _ in range(25):
            ctx["counter"].incr("s1")
    threads = [threading.Thread(target=work) for _ in range(8)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert ctx["counter"].counts["s1"] == 200


def test_bug10_token_reaches_the_service_behind_the_gateway(ctx):
    resp = gateway.dispatch(ctx, "GET", "/v2/usage", {"user_id": "u1"}, headers=token("u1"))
    assert resp.status_code == 200
