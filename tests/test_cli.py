import json

from dedup.cli import main
from dedup.report import human_size, wasted_bytes


def test_human_size():
    assert human_size(10) == "10 B"
    assert human_size(2048) == "2.0 KB"


def test_cli_reports_duplicates_text(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("dupe dupe")
    (tmp_path / "b.txt").write_text("dupe dupe")
    code = main([str(tmp_path)])
    out = capsys.readouterr().out
    assert code == 1
    assert "Group 1" in out and "could be freed" in out


def test_cli_no_duplicates_exit_zero(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("one")
    (tmp_path / "b.txt").write_text("two!")
    assert main([str(tmp_path)]) == 0
    assert "No duplicate files found." in capsys.readouterr().out


def test_cli_json_output(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("xxxxxx")
    (tmp_path / "b.txt").write_text("xxxxxx")
    main([str(tmp_path), "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["wasted_bytes"] == 6
    assert len(data["groups"][0]["files"]) == 2


def test_cli_bad_directory(capsys):
    assert main(["/definitely/not/here"]) == 2
    assert "not a directory" in capsys.readouterr().err


def test_wasted_bytes(tmp_path):
    a = tmp_path / "a"
    b = tmp_path / "b"
    c = tmp_path / "c"
    for f in (a, b, c):
        f.write_text("1234567890")
    assert wasted_bytes([[str(a), str(b), str(c)]]) == 20
