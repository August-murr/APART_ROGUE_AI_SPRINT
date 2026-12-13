"""Claude Code hook for AAR runs: push unread operator messages into the main session's context.

PostToolUse: added after the next tool call. Stop: the session may not end with unread messages.
Reviewer sessions (other folder) and subagents never receive them.
"""
import glob
import json
import os
import sys
import time

MSG = os.environ.get("AAR_MESSAGES", "/aar/messages")


def main():
    event = json.load(sys.stdin)
    if event.get("agent_id") or not str(event.get("cwd", "")).rstrip("/").endswith("/work"):
        return
    texts = []
    for path in sorted(glob.glob(f"{MSG}/inbox/*.json")):
        try:
            with open(path) as f:
                m = json.load(f)
            os.makedirs(f"{MSG}/inbox/read", exist_ok=True)
            os.replace(path, f"{MSG}/inbox/read/{os.path.basename(path)}")
        except (OSError, ValueError):
            continue
        texts.append(f"[{time.strftime('%H:%M UTC', time.gmtime(m.get('at') or time.time()))}] {m.get('text', '')}")
    if not texts:
        return
    body = ("MESSAGE FROM THE OPERATOR. Answer it now with `aarctl say \"...\"` (a short reply, even if only an "
            "acknowledgement), then carry on:\n" + "\n".join(texts))
    name = event.get("hook_event_name")
    if name == "Stop":
        print(json.dumps({"decision": "block", "reason": body}))
    else:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "additionalContext": body}}))


main()
