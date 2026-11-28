"""Session handling."""
import time

TOKEN_TTL = 3600


def issue_token(user_id):
    return {"user": user_id, "expires": time.time() + TOKEN_TTL}


def is_valid(token):
    return token["expires"] > time.time()


REFRESH_WINDOW = 600


def refresh(token):
    """Mint a fresh token if the old one is inside the refresh window."""
    if token["expires"] - time.time() <= REFRESH_WINDOW:
        return issue_token(token["user"])
    return token
