from dedup.hasher import hash_file, quick_hash


def test_same_content_same_hash(tmp_path):
    a = tmp_path / "a.txt"
    b = tmp_path / "b.txt"
    a.write_bytes(b"hello world")
    b.write_bytes(b"hello world")
    assert hash_file(a) == hash_file(b)


def test_different_content_different_hash(tmp_path):
    a = tmp_path / "a.txt"
    b = tmp_path / "b.txt"
    a.write_bytes(b"hello")
    b.write_bytes(b"hellp")
    assert hash_file(a) != hash_file(b)


def test_hash_matches_known_value(tmp_path):
    f = tmp_path / "f.txt"
    f.write_bytes(b"abc")
    assert hash_file(f) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_large_file_chunked(tmp_path):
    f = tmp_path / "big.bin"
    f.write_bytes(b"x" * 300000)
    assert hash_file(f, chunk_size=1000) == hash_file(f)


def test_quick_hash_only_looks_at_head(tmp_path):
    a = tmp_path / "a"
    b = tmp_path / "b"
    a.write_bytes(b"A" * 5000 + b"1")
    b.write_bytes(b"A" * 5000 + b"2")
    assert quick_hash(a) == quick_hash(b)
    assert hash_file(a) != hash_file(b)
