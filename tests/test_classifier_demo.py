from zero_track.classify_body import classify_fixed_path_body

def test_git_config_supported():
    r = classify_fixed_path_body("/.git/config", "[core]\n\trepositoryformatversion = 0\n")
    assert r["is_content_supported"]

def test_spa_not_env():
    r = classify_fixed_path_body("/.env", "<!DOCTYPE html><html><div id='root'></div></html>")
    assert r["disposition"] == "SPA_CATCHALL"

def test_placeholder_env():
    r = classify_fixed_path_body("/.env", "API_KEY=YOUR_API_KEY_HERE\n")
    assert r["disposition"] == "PLACEHOLDER_ONLY"

def test_actuator_env():
    r = classify_fixed_path_body("/actuator/env", '{"propertySources":[]}')
    assert r["is_content_supported"]
