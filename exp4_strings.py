"""E4 example: string cleaning, searching and validation."""


def clean_name(raw):
    """Strip ends, collapse repeated spaces and convert to Title Case."""
    return " ".join(str(raw).strip().split()).title()


def make_username(name):
    """Return first initial + surname in lowercase (e.g. Kabir Singh -> ksingh)."""
    cleaned = clean_name(name)
    if not cleaned:
        return ""
    parts = cleaned.split()
    if len(parts) == 1:
        return parts[0].lower()
    return (parts[0][0] + "".join(parts[1:])).lower()


def valid_roll(roll):
    """A valid roll has one leading letter followed only by digits."""
    roll = str(roll).strip().upper()
    return bool(roll) and roll.isalnum() and roll[0].isalpha() and roll[1:].isdigit()


def search_names(query, names):
    """Return names containing query, ignoring case; empty query returns []."""
    q = str(query).strip().lower()
    if not q:
        return []
    return [name for name in names if q in str(name).lower()]
