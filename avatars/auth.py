"""Toy token check. Valid token looks like: `Bearer sandbox.<user_id>.ok`."""

from avatars.http import HTTPException


def verify_jwt(headers):
    """Return the user_id in the token, or raise 401."""
    value = {k.lower(): v for k, v in (headers or {}).items()}.get("authorization", "")
    parts = value.split(".")
    if not value.startswith("Bearer sandbox.") or len(parts) != 3 or parts[2] != "ok":
        raise HTTPException(401, "Missing or invalid token")
    return parts[1]
