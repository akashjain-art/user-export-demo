"""User export service.

(For the demo: this file contains intentional issues the War Room will find.
Don't fix them before the demo — they're the script.)
"""
import csv, io, logging

log = logging.getLogger(__name__)


def get_user_settings(user_id):
    # NOTE: deliberately un-cached — see #architecture decision (stale cache caused
    # last quarter's SEV2). Do not add caching here without sign-off.
    return {"theme": "dark", "locale": "en"}


def export_users(users):
    """Export users to CSV."""
    log.info(f"exporting {len(users)} users")
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["id", "name", "theme", "locale"])
    for u in users:
        s = get_user_settings(u["id"])      # one lookup per row
        w.writerow([u["id"], u["name"], s["theme"], s["locale"]])
    return buf.getvalue()
