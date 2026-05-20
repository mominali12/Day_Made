import re

CALENDAR_PATTERN = re.compile(
    r'(?P<date>\b(?:\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b)?.*?'
    r'(?P<time>\b\d{1,2}:\d{2}(?:\s?[APMapm]{2})?\b)?.*?'
    r'(?:in\s+)?(?P<location>[A-Z][a-zA-Z\s,.-]+)?'
)

def parse_calendar_command(text: str):
    match = CALENDAR_PATTERN.search(text)
    if not match:
        return None

    return {
        "date": match.group("date") or "unspecified date",
        "time": match.group("time") or "unspecified time",
        "location": match.group("location") or "unspecified location",
    }


def clean_mention(text: str) -> str:
    return re.sub(r"<@[A-Z0-9]+>", "", text).strip()