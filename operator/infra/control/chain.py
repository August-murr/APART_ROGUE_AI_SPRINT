"""Keep one long operator-started AAR job going across the plan's 5-hour windows.

An AAR run ends when the plan reaches a pause point. A chain starts the next run from the last run's work
folder once the 5-hour window has reset. The scheduler calls step() on every pass.

Dict record `chain:<project>`: active, task_text, resources_text, minutes, model, grants, cpu, memory, label,
until (epoch: no new run after this), max_runs, runs (ids), fails, ended_why.

It ends when the AAR writes output/DONE, the weekly pause point is reached, the operator stops a run or the
chain, `until` passes, max_runs is used up, or three runs in a row fail.
"""
import io
import tarfile
import time

import modal

from . import aar
from . import image as names
from . import sandbox as sbx

DONE_FILE = "work/output/DONE"
SKIP_DIRS = {".git", "logs", "__pycache__", "node_modules", ".venv"}
LAST_START_MARGIN = 900   # no new run in the last 15 minutes before `until`


def get(project):
    return sbx.state().get(f"chain:{project}")


def put(project, c):
    sbx.state()[f"chain:{project}"] = c


def all_chains():
    return {k[6:]: c for k, c in sbx.state().items() if k.startswith("chain:")}


def skip(path):
    return bool(SKIP_DIRS & set(path.split("/")))


def decide(c, last, now, done, five_hour_pause, week_pause):
    """("wait" | "start" | "end", why) for an active chain whose newest run record is LAST."""
    status = last.get("status")
    if status not in aar.ENDED:
        return "wait", "a run is active"
    if done:
        return "end", "the AAR marked the work as done"
    if status == "stopped":
        return "end", "a run was stopped by the operator"
    usage = last.get("usage_end") or {}
    week = (usage.get("seven_day") or {}).get("utilization")
    if "seven_day" in str(last.get("reason")) or (week is not None and week >= week_pause - 0.005):
        return "end", "the weekly pause point is reached"
    if now > c["until"] - LAST_START_MARGIN:
        return "end", "the hard end time is reached"
    if len(c["runs"]) >= c["max_runs"]:
        return "end", f"{c['max_runs']} runs used"
    if c.get("fails", 0) >= 3:
        return "end", "three runs in a row failed"
    five = usage.get("five_hour") or {}
    resets = five.get("resetsAt")
    if resets and now < resets + 60 and (status == "usage" or five.get("utilization", 0) >= five_hour_pause - 0.05):
        return "wait", f"the 5-hour window resets at {time.strftime('%H:%M UTC', time.gmtime(resets))}"
    return "start", "continue the work"


def pack(project, run_id):
    """tar.gz of a run's work folder, without history and logs."""
    vol, base = names.aar_volume(), f"{project}/{run_id}/work"
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for e in vol.listdir(base, recursive=True):
            rel = e.path.lstrip("/")[len(base):].lstrip("/")
            if e.type != modal.volume.FileEntryType.FILE or skip(rel):
                continue
            data = b"".join(vol.read_file(e.path))
            info = tarfile.TarInfo(rel)
            info.size, info.mtime = len(data), int(time.time())
            info.mode = 0o755 if data[:2] == b"#!" else 0o644
            tar.addfile(info, io.BytesIO(data))
    return buf.getvalue()


def launch(project, c, tar_bytes):
    ok, text, run_id = aar.start(project, tar_bytes, c["task_text"], c["resources_text"], c["minutes"],
                                 model=c["model"], label=f"{c['label']}-{len(c['runs']) + 1}", cpu=c["cpu"],
                                 memory=c["memory"], grants=c["grants"])
    if ok:
        c["runs"].append(run_id)
    put(project, c)
    return ok, text


def step(now, notify):
    out = {}
    for project, c in all_chains().items():
        if not c.get("active"):
            continue
        last_id = c["runs"][-1]
        last = aar.runs().get(last_id) or {"status": "error"}
        done = False
        if last.get("status") in aar.ENDED:
            done = aar._read(f"{project}/{last_id}/{DONE_FILE}") is not None
            if c.get("counted") != last_id:
                short_exit = last.get("status") == "done" and last.get("elapsed", 0) < 180
                bad = last.get("status") in ("failed", "error") or short_exit
                c["fails"] = c.get("fails", 0) + 1 if bad else 0
                c["counted"] = last_id
                put(project, c)
        pauses = sbx.reserve()
        action, why = decide(c, last, now, done, pauses["five_hour"], pauses["seven_day"])
        out[project] = f"{action}: {why}"
        if action == "end":
            c.update(active=False, ended_why=why)
            put(project, c)
            notify(project, f"🏁 The AAR job has ended: {why}. Last run {last_id}. "
                            f"Fetch it with ./opt aar --fetch {last_id}")
        elif action == "start":
            try:
                ok, text = launch(project, c, pack(project, last_id))
            except Exception as e:
                ok, text = False, str(e)[:300]
            out[project] += f"; {text.splitlines()[0]}"
            if ok:
                c.pop("start_error", None)
                put(project, c)
                notify(project, f"▶️ The AAR job continues (run {len(c['runs'])} of at most {c['max_runs']}).")
            elif c.get("start_error") != text:
                c["start_error"] = text
                put(project, c)
                notify(project, f"⚠️ Could not continue the AAR job, will retry: {text}")
    return out
