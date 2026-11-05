from pathlib import Path
from zero_track.pipeline_demo import run_demo

def test_run_demo_on_examples():
    root = Path(__file__).resolve().parents[1] / "examples" / "sample_results"
    t = run_demo(root)
    assert t["content_supported"] >= 2
    assert t["spa_rejected"] >= 1
    assert (root / "triage" / "OPEN_FIRST.md").is_file()
