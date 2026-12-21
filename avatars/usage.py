"""Per-user token usage dashboard data."""

from avatars.auth import verify_jwt
from avatars.http import HTTPException, Response
from avatars.tokens import count_tokens


def user_usage(db, user_id, headers):
    caller = verify_jwt(headers)
    if caller != user_id:
        raise HTTPException(403, "Token does not belong to this user")
    projects = []
    for project in db["projects"].find({"user_id": user_id}):
        msgs = db["messages"].find({"project_id": project["project_id"]})
        projects.append({
            "project_id": project["project_id"],
            "messages": len(msgs),
            "tokens": count_tokens([m["text"] for m in msgs]),
        })
    return Response(200, {"user_id": user_id, "projects": projects,
                          "total_tokens": sum(p["tokens"] for p in projects)})
