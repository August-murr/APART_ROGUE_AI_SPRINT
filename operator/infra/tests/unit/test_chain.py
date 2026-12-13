import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from control import chain  # noqa: E402

C = {"runs": ["r001"], "until": 100_000, "max_runs": 3}


def run(status="usage", five=0.81, resets=5_000, week=0.75, reason=""):
    return {"status": status, "reason": reason, "usage_end": {
        "five_hour": {"utilization": five, "resetsAt": resets}, "seven_day": {"utilization": week}}}


def act(last, now=1_000, done=False, c=C):
    return chain.decide(c, last, now, done, 0.80, 0.92)[0]


def test_waits_for_the_window_then_continues():
    assert act(run()) == "wait"
    assert act(run(), now=5_100) == "start"


def test_active_run_is_left_alone():
    assert act({"status": "running"}) == "wait"


def test_ends():
    assert act(run(), done=True) == "end"
    assert act(run(week=0.92), now=6_000) == "end"
    assert act(run(reason="the plan's seven_day usage is at 92%")) == "end"
    assert act(run(status="stopped"), now=6_000) == "end"
    assert act(run(), now=99_900) == "end"
    assert act(run(), now=6_000, c={**C, "runs": [1, 2, 3]}) == "end"
    assert act(run(), now=6_000, c={**C, "fails": 3}) == "end"


def test_normal_exit_with_room_left_continues_at_once():
    assert act(run(status="done", five=0.3)) == "start"


def test_logs_and_history_are_not_carried_over():
    assert chain.skip("logs/session.jsonl") and chain.skip(".git/HEAD")
    assert not chain.skip("output/results/a.json")
