#!/usr/bin/env python3
# PreToolUse Bash, a la place de RTK (jamais en plus) : garde la fin de la sortie des tests,
# conserve le code de sortie, ecrit la sortie complete dans un fichier nomme.
import json, os, re, shlex, sys, tempfile
if os.environ.get("SKILLS_HOOKS_OFF") == "1" or os.environ.get("SKILLS_HOOK_TEST_TAIL") == "0": sys.exit(0)
try:
    ev = json.load(sys.stdin)
    ti = ev.get("tool_input", {})
    cmd = ti.get("command", "")
    # commande simple seulement : pas de pipe, redirection, substitution ni enchainement
    if re.fullmatch(r"(npm (run )?test|pnpm test|yarn test|npx (vitest|jest)|pytest|python3? -m pytest|go test|cargo test)( [^;&|<>`$\\\n]*)?", cmd):
        log = os.path.join(ev.get("scratchpad_dir") or tempfile.gettempdir(), "test-" + os.path.basename(str(ev.get("tool_use_id", "last"))) + ".log")
        q = shlex.quote(log)
        new = (f"{cmd} > {q} 2>&1; s=$?; tail -n 120 {q}; "
               f"echo \"[120 dernieres lignes sur $(wc -l < {q}) ; sortie complete dans \"{q}\", a fouiller avec Grep ; code de sortie $s]\"; exit $s")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": dict(ti, command=new)}}))
except Exception:
    pass
sys.exit(0)
