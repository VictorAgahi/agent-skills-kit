#!/usr/bin/env python3
# PreToolUse Read (optional, inactive without SKILLS_HOOK_READ_WINDOW=1): caps the read of a long file, and says so.
import json, os, sys
if os.environ.get("SKILLS_HOOKS_OFF") == "1" or os.environ.get("SKILLS_HOOK_READ_WINDOW") != "1": sys.exit(0)
MAX_LINES, WINDOW = 1200, 400  # conventions to test, not optimums
try:
    ti = json.load(sys.stdin).get("tool_input", {})
    p = ti.get("file_path", "")
    if "offset" in ti or "limit" in ti or not os.path.isfile(p) or os.path.getsize(p) > 5_000_000: sys.exit(0)
    if os.path.splitext(p)[1].lower() in (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".ipynb"): sys.exit(0)
    with open(p, "rb") as f: n = sum(1 for _ in f)
    if n > MAX_LINES:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
            "updatedInput": dict(ti, limit=WINDOW),
            "additionalContext": f"{p} has {n} lines; only lines 1 to {WINDOW} are shown. Use offset and limit, or Grep, for the rest."}}))
except Exception:
    pass
sys.exit(0)
