#!/usr/bin/env python3
# PreToolUse Bash|Read|Grep|Glob|WebFetch|Edit|Write|NotebookEdit: flags a call repeated without progress. Never blocks.
# Progress = an edit not made before in the session, or a call not made since that edit. It sees calls, not their results.
import hashlib, json, os, sys, tempfile
if os.environ.get("SKILLS_HOOKS_OFF") == "1" or os.environ.get("SKILLS_HOOK_LOOP") == "0": sys.exit(0)
try:
    ev = json.load(sys.stdin)
    tool, args = ev.get("tool_name"), dict(ev.get("tool_input") or {})
    args.pop("description", None)  # the model rewords it from one identical command to the next
    key = hashlib.sha256(json.dumps([tool, args], sort_keys=True).encode()).hexdigest()[:16]
    d = ev.get("scratchpad_dir") or tempfile.gettempdir()
    path = os.path.join(d, "loop-" + os.path.basename(str(ev.get("session_id"))) + "-" + os.path.basename(str(ev.get("agent_id", "main"))))
    try:
        with open(path) as f: edits, known, tail = json.load(f)
    except (OSError, ValueError, TypeError): edits, known, tail = [], [], []
    if tool in ("Edit", "Write", "NotebookEdit") and key not in edits: edits, known, tail = edits + [key], [], []
    elif key not in known: known, tail = known + [key], []
    else: tail = tail + [key]
    with open(path, "w") as f: json.dump([edits[-200:], known[-200:], tail[-200:]], f)
    n = tail.count(key)
    if n in (2, 5) and all(tail.count(k) < n for k in set(tail) - {key}):  # one hint per stall, one more if it goes on
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext":
            f"This {tool} call has already been made {n} times with the same arguments, and none of the last {len(tail)} calls was new (no new edit either)."}}))
except Exception:
    pass
sys.exit(0)
