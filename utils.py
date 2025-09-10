from datetime import datetime
import re

def parse_intake_to_date(intake_str):
    if not intake_str:
        return None
    for fmt in ("%b %Y", "%B %Y"):
        try:
            return datetime.strptime(intake_str, fmt).date()
        except Exception:
            pass
    cleaned = re.sub(r'[-,]', ' ', intake_str)
    for fmt in ("%b %Y", "%B %Y"):
        try:
            return datetime.strptime(cleaned, fmt).date()
        except Exception:
            pass
    return None
