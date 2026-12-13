import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from control import gpu  # noqa: E402


def test_job_spec():
    assert gpu.parse(b'{"script": "run.py", "minutes": 30}') == ("run.py", 30.0)
    for bad in (b"x", b'{"script": "a;rm.py", "minutes": 5}', b'{"script": "run.py", "minutes": 500}'):
        assert isinstance(gpu.parse(bad), str)
    assert gpu.reserve(gpu.MAX_MINUTES) < gpu.LIMIT_USD < 10


def hook(tmp_path, **event):
    out = subprocess.run([sys.executable, str(ROOT / "control/inbox_hook.py")], input=json.dumps(event), text=True,
                         capture_output=True, env={**os.environ, "AAR_MESSAGES": str(tmp_path)}, check=True).stdout
    return json.loads(out) if out else None


def test_hook_delivers_once_to_the_main_session_only(tmp_path):
    (tmp_path / "inbox").mkdir()
    (tmp_path / "inbox/1.json").write_text(json.dumps({"at": 0, "text": "hello"}))
    assert hook(tmp_path, hook_event_name="PostToolUse", cwd="/tmp/review") is None
    assert hook(tmp_path, hook_event_name="PostToolUse", cwd="/x/work", agent_id="a") is None
    got = hook(tmp_path, hook_event_name="PostToolUse", cwd="/x/work")
    assert "hello" in got["hookSpecificOutput"]["additionalContext"]
    assert hook(tmp_path, hook_event_name="Stop", cwd="/x/work") is None
    (tmp_path / "inbox/2.json").write_text(json.dumps({"at": 0, "text": "again"}))
    assert hook(tmp_path, hook_event_name="Stop", cwd="/x/work")["decision"] == "block"
