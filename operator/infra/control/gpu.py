"""GPU jobs for an operator-started AAR chain, without giving the AAR any Modal access.

The AAR writes work/gpu_jobs/<name>/job.json ({"script": "run.py", "minutes": 30}) next to the files the job
needs. The scheduler copies the folder into a T4 sandbox with no secrets, runs the script (it writes into out/),
and copies out/, run.log and status.json back. Money is capped by LIMIT_USD; a job reserves its worst case.

Also forwards the AAR's `aarctl say/ask` messages to Telegram.
"""
import io
import json
import re
import time

import modal

from . import aar
from . import chain
from . import image as names
from . import sandbox as sbx

LIMIT_USD = 9.0
RATE = 0.000164 + 2 * 0.0000131 + 12 * 0.00000222   # T4, 2 cores, 12 GiB, per second
MAX_MINUTES = 90
EXTRA = 600              # seconds the sandbox stays after the script's limit, to be collected
MAX_BYTES = 200 * 2**20


def jobs():
    return {k[7:]: j for k, j in sbx.state().items() if k.startswith("gpujob:")}


def put(key, j):
    sbx.state()[f"gpujob:{key}"] = j


def spent():
    return sum(j.get("cost", j.get("reserved", 0.0)) for j in jobs().values())


def parse(raw):
    """job.json -> (script, minutes), or a string saying what is wrong."""
    try:
        spec = json.loads(raw)
        script, minutes = str(spec["script"]), float(spec["minutes"])
    except (ValueError, KeyError, TypeError):
        return 'job.json needs {"script": "run.py", "minutes": 30}'
    if not re.fullmatch(r"[\w.-]+\.py", script) or not 1 <= minutes <= MAX_MINUTES:
        return f"script must be a .py file in the job folder and minutes 1-{MAX_MINUTES}"
    return script, minutes


def reserve(minutes):
    return RATE * (minutes * 60 + EXTRA)


def _deliver(project, run_id, rel, data):
    """Write a file into the job folder of the running AAR, or of its last run."""
    r = aar.runs().get(run_id) or {}
    sb = aar._sandbox(r) if r.get("status") not in aar.ENDED else None
    if sb is not None:
        sb.exec("mkdir", "-p", f"/aar/work/{rel.rsplit('/', 1)[0]}").wait()
        sb.filesystem.write_bytes(data, f"/aar/work/{rel}")
        sb.exec("chown", "-R", "1000:1000", "/aar/work/gpu_jobs").wait()
    else:
        with names.aar_volume().batch_upload(force=True) as up:
            up.put_file(io.BytesIO(data), f"/{project}/{run_id}/work/{rel}")


def _status(project, run_id, name, **info):
    info["spent_usd"] = round(spent(), 2)
    info["limit_usd"] = LIMIT_USD
    _deliver(project, run_id, f"gpu_jobs/{name}/status.json", json.dumps(info).encode())


def _start(project, run_id, name, now):
    vol, base = names.aar_volume(), f"{project}/{run_id}/work/gpu_jobs/{name}"
    files = {}
    for e in vol.listdir(base, recursive=True):
        rel = e.path.lstrip("/")[len(base):].lstrip("/")
        if e.type == modal.volume.FileEntryType.FILE and not rel.startswith("out/") and rel != "status.json":
            files[rel] = e
    if sum(e.size for e in files.values()) > MAX_BYTES:
        return {"state": "refused", "why": "job folder over 200 MB", "cost": 0.0}
    parsed = parse(b"".join(vol.read_file(f"{base}/job.json")))
    if isinstance(parsed, str):
        return {"state": "refused", "why": parsed, "cost": 0.0}
    script, minutes = parsed
    if spent() + reserve(minutes) > LIMIT_USD:
        return {"state": "refused", "why": f"over the ${LIMIT_USD:g} GPU limit (${spent():.2f} used)", "cost": 0.0}
    app = modal.App.lookup(names.APP, create_if_missing=True)
    sb = modal.Sandbox.create("sleep", str(int(minutes * 60 + EXTRA)), app=app, image=modal.Image.from_id(sbx.state()["gpu_image_id"]), gpu="T4",
                              cpu=2, memory=12288, timeout=int(minutes * 60 + EXTRA), tags={"gpujob": name})
    for rel, e in files.items():
        sb.exec("mkdir", "-p", f"/job/{rel}".rsplit("/", 1)[0]).wait()
        sb.filesystem.write_bytes(b"".join(vol.read_file(e.path)), f"/job/{rel}")
    sb.exec("bash", "-c", "mkdir -p /job/out && cd /job && (setsid bash -c 'HF_HOME=/tmp/hf timeout "
            f"{int(minutes * 60)} python {script} > run.log 2>&1; echo $? > exit_code' < /dev/null > /dev/null 2>&1 &)"
            ).wait()
    return {"state": "running", "sandbox_id": sb.object_id, "started": now, "reserved": reserve(minutes)}


def _collect(project, run_id, name, j, now):
    sb = modal.Sandbox.from_id(j["sandbox_id"])
    if sb.poll() is None:
        done = sb.exec("cat", "/job/exit_code")
        code = done.stdout.read().strip()
        if done.wait() != 0:
            return None
        listing = sb.exec("find", "/job/out", "/job/run.log", "-type", "f").stdout.read().split()
        for path in listing[:200]:
            _deliver(project, run_id, f"gpu_jobs/{name}/{path[len('/job/'):]}", sb.filesystem.read_bytes(path))
        sb.terminate()
        j.update(state="done" if code == "0" else "failed", exit_code=code)
    else:
        j.update(state="failed", why="the sandbox ended before the job was collected")
    j["cost"] = round(min(j["reserved"], RATE * (now - j["started"])), 4)
    return j


def step(now, notify):
    out = {}
    for project, c in chain.all_chains().items():
        run_id = (c.get("runs") or [None])[-1]
        if not c.get("active") or not run_id:
            continue
        _forward(project, c, run_id, notify)
        vol, base = names.aar_volume(), f"{project}/{run_id}/work/gpu_jobs"
        try:
            found = [e.path.rstrip("/").rsplit("/", 2) for e in vol.listdir(base, recursive=True)
                     if e.path.endswith("/job.json")]
        except (FileNotFoundError, modal.exception.NotFoundError):
            found = []
        running = any(j["state"] == "running" for j in jobs().values())
        for parts in sorted(found, key=lambda p: p[-2]):
            name = parts[-2]
            key = f"{project}:{name}"
            j = jobs().get(key)
            try:
                if j is None and not running:
                    j = _start(project, run_id, name, now)
                    put(key, j)
                    running = j["state"] == "running"
                    _status(project, run_id, name, **{k: j[k] for k in ("state", "why") if k in j})
                    out[name] = j["state"]
                    notify(project, f"🖥 GPU job {name}: {j['state']} {j.get('why', '')}")
                elif j and j["state"] == "running" and _collect(project, run_id, name, j, now):
                    put(key, j)
                    running = False
                    _status(project, run_id, name, state=j["state"], exit_code=j.get("exit_code"), cost=j["cost"])
                    out[name] = j["state"]
                    notify(project, f"🖥 GPU job {name}: {j['state']}, ${j['cost']:.2f} (${spent():.2f} of ${LIMIT_USD:g})")
            except Exception as e:
                out[name] = f"error: {e}"[:300]
    return out


def _forward(project, c, run_id, notify):
    raw = aar._read(f"{project}/{run_id}/messages/outbox.jsonl")
    lines = (raw or b"").decode(errors="replace").splitlines()
    seen = c.get("said", {}).get(run_id, 0)
    for line in lines[seen:]:
        try:
            notify(project, f"🗣 AAR: {json.loads(line)['text'][:1500]}")
        except (ValueError, KeyError):
            pass
    if len(lines) > seen:
        fresh = chain.get(project)
        fresh.setdefault("said", {})[run_id] = len(lines)
        chain.put(project, fresh)
