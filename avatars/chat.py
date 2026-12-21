"""Chat endpoint: store the visitor message and count it per session."""

from avatars.http import Response


def send_message(db, counter, body):
    db["messages"].insert_one({
        "user_id": body["user_id"], "project_id": body["project_id"],
        "session_id": body["session_id"], "text": body["text"],
    })
    return Response(200, {"session_id": body["session_id"],
                          "count": counter.incr(body["session_id"])})
