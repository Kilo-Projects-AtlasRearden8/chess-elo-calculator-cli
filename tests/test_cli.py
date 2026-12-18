"""Tests for the command-line interface."""

from elo_cli.cli import main


def test_add_player(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code = main(["--file", "elo.json", "add-player", "Ada", "--rating", "1400"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Ada" in out and "1400" in out


def test_record_match(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main(["--file", "elo.json", "add-player", "White", "--rating", "1200"])
    main(["--file", "elo.json", "add-player", "Black", "--rating", "1200"])
    code = main(["--file", "elo.json", "record", "White", "Black", "1-0"])
    assert code == 0
    out = capsys.readouterr().out
    assert "1216" in out
    assert "1184" in out


def test_record_unknown_player(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code = main(["--file", "elo.json", "record", "Ada", "Maya", "1-0"])
    assert code == 1
    err = capsys.readouterr().err
    assert "unknown" in err.lower()


def test_ratings_empty(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code = main(["--file", "elo.json", "ratings"])
    assert code == 0
    assert "No players yet" in capsys.readouterr().out


def test_expected(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main(["--file", "elo.json", "add-player", "Ada", "--rating", "1400"])
    main(["--file", "elo.json", "add-player", "Bob", "--rating", "1200"])
    code = main(["--file", "elo.json", "expected", "Ada", "Bob"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Expected score" in out


def test_record_draw(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main(["--file", "elo.json", "add-player", "White", "--rating", "1200"])
    main(["--file", "elo.json", "add-player", "Black", "--rating", "1200"])
    code = main(["--file", "elo.json", "record", "White", "Black", "1/2-1/2"])
    assert code == 0
    out = capsys.readouterr().out
    assert "1200" in out


def test_history(capsys, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main(["--file", "elo.json", "add-player", "White", "--rating", "1200"])
    main(["--file", "elo.json", "add-player", "Black", "--rating", "1200"])
    main(["--file", "elo.json", "record", "White", "Black", "1-0"])
    code = main(["--file", "elo.json", "history"])
    assert code == 0
    out = capsys.readouterr().out
    assert "White" in out and "Black" in out

