#!/usr/bin/env python3
# Stop (async) : un fichier JSON par session, reecrit a chaque fin de tour. Aucune sortie vers le modele.
import json, os, sys
if os.environ.get("SKILLS_HOOKS_OFF") == "1": sys.exit(0)
try:
    ev = json.load(sys.stdin)
    seen, t = set(), {"requests": 0, "input": 0, "output": 0, "cache_read": 0, "cache_write": 0}
    with open(os.path.expanduser(ev["transcript_path"]), errors="replace") as f:
        for line in f:
            try: e = json.loads(line)
            except ValueError: continue
            m = e.get("message") or {}
            u = m.get("usage")
            if e.get("type") != "assistant" or not u or m.get("id") in seen: continue
            seen.add(m.get("id"))  # une requete API = plusieurs lignes, dedoublonner
            t["requests"] += 1
            t["input"] += u.get("input_tokens", 0); t["output"] += u.get("output_tokens", 0)
            t["cache_read"] += u.get("cache_read_input_tokens", 0)
            t["cache_write"] += u.get("cache_creation_input_tokens", 0)
    t.update(session=ev.get("session_id"), cwd=ev.get("cwd"), variant=os.environ.get("SKILLS_HOOKS_VARIANT", ""))
    d = os.environ.get("SKILLS_METRICS_DIR", os.path.expanduser("~/.claude/metrics"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, os.path.basename(str(ev.get("session_id"))) + ".json"), "w") as f:
        json.dump(t, f)
except Exception:
    pass  # ne jamais gener la session
sys.exit(0)
