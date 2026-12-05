#!/usr/bin/env python3
# PreToolUse Bash|Read|Grep|Glob|WebFetch: flags a repeated identical call. Never blocks.
import hashlib, json, os, sys, tempfile
if os.environ.get("SKILLS_HOOKS_OFF") == "1" or os.environ.get("SKILLS_HOOK_LOOP") == "0": sys.exit(0)
try:
    ev = json.load(sys.stdin)
    key = hashlib.sha256(json.dumps([ev.get("tool_name"), ev.get("tool_input")], sort_keys=True).encode()).hexdigest()[:16]
    d = ev.get("scratchpad_dir") or tempfile.gettempdir()
    path = os.path.join(d, "loop-" + os.path.basename(str(ev.get("session_id"))) + "-" + os.path.basename(str(ev.get("agent_id", "main"))))
    try: hist = open(path).read().split()
    except OSError: hist = []
    hist = (hist + [key])[-8:]  # 8-call window: no lasting false positive after compaction
    with open(path, "w") as f: f.write(" ".join(hist))
    n = hist.count(key)
    if n in (3, 6):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext":
            f"This {ev.get('tool_name')} call has already been made {n - 1} times with the same arguments in the last 8 calls."}}))
except Exception:
    pass
sys.exit(0)
