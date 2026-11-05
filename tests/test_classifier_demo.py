
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from classify_info_disclosure_body import classify_fixed_path_body

def test_git_head_supported():
    r = classify_fixed_path_body("/.git/HEAD", "ref: refs/heads/main\n")
    assert r["is_content_supported"]

def test_spa_not_env():
    r = classify_fixed_path_body("/.env", "<!DOCTYPE html><html><div id='root'></div></html>")
    assert r["disposition"] == "SPA_CATCHALL"

def test_placeholder_env():
    r = classify_fixed_path_body("/.env", "API_KEY=YOUR_API_KEY_HERE\n")
    assert r["disposition"] == "PLACEHOLDER_ONLY"
