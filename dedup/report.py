"""Format duplicate groups as text or JSON and compute wasted space."""
import json
import os


def wasted_bytes(groups):
    """Bytes that could be freed by keeping one copy per group."""
    total = 0
    for group in groups:
        size = os.path.getsize(group[0])
        total += size * (len(group) - 1)
    return total


def human_size(n):
    value = float(n)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return "%d B" % value if unit == "B" else "%.1f %s" % (value, unit)
        value /= 1024


def to_text(groups):
    if not groups:
        return "No duplicate files found."
    lines = []
    for i, group in enumerate(groups, 1):
        size = os.path.getsize(group[0])
        lines.append("Group %d (%s each, %d copies)" % (i, human_size(size), len(group)))
        for p in group:
            lines.append("  " + p)
    lines.append("")
    lines.append("Space that could be freed: " + human_size(wasted_bytes(groups)))
    return "\n".join(lines)


def to_json(groups):
    payload = {
        "groups": [{"size": os.path.getsize(g[0]), "files": g} for g in groups],
        "wasted_bytes": wasted_bytes(groups),
    }
    return json.dumps(payload, indent=2)
