"""Content hashing helpers."""
import hashlib

CHUNK_SIZE = 1024 * 64


def hash_file(path, algorithm="sha256", chunk_size=CHUNK_SIZE):
    """Return the hex digest of a file, reading it in chunks."""
    h = hashlib.new(algorithm)
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def quick_hash(path, size=4096):
    """Hash only the first size bytes. Cheap pre-filter before a full hash."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read(size))
    return h.hexdigest()
