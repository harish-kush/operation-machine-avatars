"""Read KEY=VALUE settings files (the real repo ships a CRLF `.env.local`)."""


def parse_env(text):
    out = {}
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        out[key.strip()] = value.strip(' "')
    return out
