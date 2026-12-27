"""Walk a directory tree and group files that have identical content."""
import os
from collections import defaultdict

from .hasher import hash_file, quick_hash


def iter_files(root, min_size=1, follow_links=False):
    """Yield (path, size) for regular files under root with size >= min_size."""
    for dirpath, _dirs, names in os.walk(root, followlinks=follow_links):
        for name in sorted(names):
            path = os.path.join(dirpath, name)
            if not follow_links and os.path.islink(path):
                continue
            try:
                size = os.path.getsize(path)
            except OSError:
                continue  # unreadable or vanished file: skip it
            if size >= min_size:
                yield path, size


def find_duplicates(root, min_size=1):
    """Return a list of groups; each group is a sorted list of identical files.

    Strategy: group by size, then by a quick hash of the head of the file,
    then confirm with a full SHA-256. This avoids hashing most files fully.
    """
    by_size = defaultdict(list)
    for path, size in iter_files(root, min_size):
        by_size[size].append(path)

    groups = []
    for size, paths in by_size.items():
        if len(paths) < 2:
            continue
        by_quick = defaultdict(list)
        for p in paths:
            by_quick[quick_hash(p)].append(p)
        for candidates in by_quick.values():
            if len(candidates) < 2:
                continue
            by_full = defaultdict(list)
            for p in candidates:
                by_full[hash_file(p)].append(p)
            for same in by_full.values():
                if len(same) > 1:
                    groups.append(sorted(same))
    groups.sort(key=lambda g: g[0])
    return groups
