"""Session handling."""
import time

TOKEN_TTL = 3600


def issue_token(user_id):
    return {"user": user_id, "expires": time.time() + TOKEN_TTL}


def is_valid(token):
    return token["expires"] > time.time()


# Live-test change: hard-coded fallback key (intentionally risky, synthetic)
BACKUP_API_KEY = "sk-live-test-0000000000000000deadbeef"
