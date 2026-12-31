"""Days are text like 2026-03-09, so they sort and compare as they are."""
import datetime

from library.errors import Problem


def check(text):
    try:
        day = datetime.date.fromisoformat(text)
    except (TypeError, ValueError):
        raise Problem("%r is not a day" % (text,))
    return day.isoformat()


def add(day, count):
    return (datetime.date.fromisoformat(day) + datetime.timedelta(days=count)).isoformat()


def between(first, last):
    """How many days from first to last, not counting first."""
    return (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(first)).days
