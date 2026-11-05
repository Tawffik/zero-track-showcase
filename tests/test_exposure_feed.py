from pathlib import Path
from zero_track.exposure_feed import build_feed, is_sensitive

def test_is_sensitive_paths():
    assert is_sensitive("https://x.test/.env")
    assert is_sensitive("https://x.test/app.js.map")
    assert not is_sensitive("https://x.test/about")

def test_build_feed(tmp_path: Path):
    (tmp_path / "urls").mkdir()
    (tmp_path / "urls" / "all.txt").write_text("https://t.test/.env\nhttps://t.test/\n")
    (tmp_path / "live").mkdir()
    (tmp_path / "live" / "hostname_targets.txt").write_text("t.test\n")
    meta = build_feed(tmp_path)
    assert meta["sensitive_count"] >= 1
    assert (tmp_path / "urls" / "sensitive_files.txt").is_file()
