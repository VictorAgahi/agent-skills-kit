#!/usr/bin/env python3
# PreToolUse Bash, instead of RTK (never in addition): keeps the tail of test output,
# preserves the exit code, writes the full output to a named file.
import json, os, re, shlex, sys, tempfile
if os.environ.get("SKILLS_HOOKS_OFF") == "1" or os.environ.get("SKILLS_HOOK_TEST_TAIL") == "0": sys.exit(0)
try:
    ev = json.load(sys.stdin)
    ti = ev.get("tool_input", {})
    cmd = ti.get("command", "")
    # simple command only: no pipe, redirection, substitution or chaining
    if re.fullmatch(r"(npm (run )?test|pnpm test|yarn test|npx (vitest|jest)|pytest|python3? -m pytest|go test|cargo test)( [^;&|<>`$\\\n]*)?", cmd):
        log = os.path.join(ev.get("scratchpad_dir") or tempfile.gettempdir(), "test-" + os.path.basename(str(ev.get("tool_use_id", "last"))) + ".log")
        q = shlex.quote(log)
        new = (f"{cmd} > {q} 2>&1; s=$?; tail -n 120 {q}; "
               f"echo \"[last 120 lines of $(wc -l < {q}); full output in \"{q}\", search it with Grep; exit code $s]\"; exit $s")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": dict(ti, command=new)}}))
except Exception:
    pass
sys.exit(0)
