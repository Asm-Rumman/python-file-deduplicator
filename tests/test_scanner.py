import os

from dedup.scanner import find_duplicates, iter_files


def make(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "one.txt").write_text("same content")
    (tmp_path / "sub" / "two.txt").write_text("same content")
    (tmp_path / "three.txt").write_text("different!!!!")
    (tmp_path / "empty.txt").write_text("")
    (tmp_path / "samesize1.txt").write_text("aaaa")
    (tmp_path / "samesize2.txt").write_text("bbbb")


def test_finds_one_group(tmp_path):
    make(tmp_path)
    groups = find_duplicates(str(tmp_path))
    assert len(groups) == 1
    names = sorted(os.path.basename(p) for p in groups[0])
    assert names == ["one.txt", "two.txt"]


def test_same_size_different_content_not_grouped(tmp_path):
    make(tmp_path)
    flat = [p for g in find_duplicates(str(tmp_path)) for p in g]
    assert not any("samesize" in os.path.basename(p) for p in flat)


def test_empty_files_ignored_by_default(tmp_path):
    make(tmp_path)
    flat = [p for g in find_duplicates(str(tmp_path)) for p in g]
    assert not any(os.path.basename(p) == "empty.txt" for p in flat)


def test_min_size_filter(tmp_path):
    make(tmp_path)
    assert find_duplicates(str(tmp_path), min_size=100) == []


def test_three_copies_in_one_group(tmp_path):
    for n in ("a", "b", "c"):
        (tmp_path / (n + ".dat")).write_text("payload")
    groups = find_duplicates(str(tmp_path))
    assert len(groups) == 1 and len(groups[0]) == 3


def test_iter_files_reports_sizes(tmp_path):
    (tmp_path / "x.txt").write_text("12345")
    items = list(iter_files(str(tmp_path)))
    assert items[0][1] == 5


def test_empty_directory(tmp_path):
    assert find_duplicates(str(tmp_path)) == []
