#!/usr/bin/env python3
"""Library measurements (reproducible, standard library only).

  measure.py footprint            fixed weight of descriptions: the whole catalogue against the detect list
  measure.py prompts DIR          write the prompts of the selection trial (full catalogue against the detect list)
  measure.py score DIR            score the answers DIR/<condition>-<n>.json ({"t1": ["skill", ...], ...})
  measure.py mcp-footprint -- CMD...   count the tools and the size of their definitions of a stdio MCP server (tools/list)
  measure.py cli-vs-mcp DIR RUNS       run GITHUB_TASKS through `claude -p` under three conditions (gh, MCP eager, MCP deferred)
  measure.py cli-vs-mcp-report DIR     tokens, requests, cost and correctness per condition and task

cli-vs-mcp needs claude, gh, docker and GITHUB_PERSONAL_ACCESS_TOKEN in the environment (passed by name to the
container, never written to disk). It spends real tokens (the 2026-12-06 trial, 37 runs with Sonnet, cost about 0.45 USD).

Weight is a character count; 4 characters per token is an approximation, not a measurement.
The selection trial only measures choosing a skill from the descriptions, with few tasks: an order of magnitude."""
import json
import os
import subprocess
import sys
from pathlib import Path

import skills

ROOT = Path(__file__).resolve().parent
# id: (task, setups to --with on top of the base, acceptable skills)
TASKS = {
    "t1": ("Our API Docker image weighs 1.8 GB and the build is slow: shrink it.", ["infra-docker", "backend"], {"docker-build-strategies"}),
    "t2": ("Write the RLS policies for the orders table in Supabase.", ["postgres", "backend"], {"supabase-postgres-best-practices"}),
    "t3": ("Review this GitHub Actions workflow: it uses pull_request_target with a checkout of the PR.", ["github-actions"], {"gha-security-review"}),
    "t4": ("CI takes 25 minutes and is expensive: cut the duration.", ["github-actions", "ci-efficiency"], {"github-actions-efficiency"}),
    "t5": ("This Compose composable recomposes too often: find out why.", ["android-compose"], {"compose-performance"}),
    "t6": ("Add an Angular form using signals.", ["angular", "frontend"], {"angular-developer"}),
    "t7": ("Write a hardened Kubernetes manifest for this service.", ["kubernetes"], {"kubernetes-skill"}),
    "t8": ("Implement the discount function with TDD: a red test, then the code.", ["backend"], {"tdd"}),
    "t9": ("The page sometimes crashes in production: find the root cause.", ["backend"], {"diagnosing-bugs"}),
    "t10": ("Audit the accessibility of this form: contrast, keyboard, screen readers.", ["frontend", "frontend-quality"], {"better-accessibility"}),
    "t11": ("Define the contract of our REST API: pagination, errors, versioning.", ["backend", "api-design"], {"api-and-interface-design"}),
    "t12": ("Write an ADR for the choice of database.", ["architecture"], {"adr"}),
    "t13": ("Set up automated releases with release-please.", ["release-please", "github-actions"], {"release-please"}),
    "t14": ("Improve the LCP of this Next.js page.", ["nextjs", "frontend"], {"next-performance", "web-perf"}),
    "t15": ("Add Prometheus metrics and alerts to this service.", ["prometheus", "performance"], {"prometheus", "observability-and-instrumentation"}),
    "t16": ("Remember for later: the service's local port is 8080.", [], {"learn"}),
}


# CLI against MCP: read-only tasks on a public repository, answers stable in time (published release,
# merged PR, locked issue). id: (prompt, strings the answer must all contain)
GITHUB_TASKS = {
    "g1": ("In the GitHub repository cli/cli, when was release v2.60.0 published? Answer with the ISO date only.",
           ["2024-10-24"]),
    "g2": ("In the GitHub repository cli/cli, list the paths of the files changed by pull request #9774. Answer with the paths only, one per line.",
           ["pkg/cmd/run/shared/shared.go", "pkg/cmd/run/shared/shared_test.go"]),
    "g3": ("In the GitHub repository cli/cli, how many comments does issue #6175 have? Answer with the number only.",
           ["74"]),
    # forces a large payload: the answer sits in the middle of 74 comments
    "g4": ("In the GitHub repository cli/cli, what is the login of the author of the 50th comment (in chronological order) on issue #6175? Answer with the login only.",
           ["ShockwaveNN"]),
}
# github/github-mcp-server v2.3.0 (revision c6b62954c062b3ad779f4e208716e09cb4a723e0), pinned by digest
GITHUB_MCP_IMAGE = "ghcr.io/github/github-mcp-server@sha256:f8ee4dedc7d5c8cb32854ab91cc92a31c55a8a5510708cf8742e9f9427588ca6"
GITHUB_MCP_CMD = ["docker", "run", "-i", "--rm", "-e", "GITHUB_PERSONAL_ACCESS_TOKEN", GITHUB_MCP_IMAGE, "stdio", "--read-only"]
# condition: (MCP servers, built-in tools, allowed tools). The user's hooks and plugins are left out
# (--setting-sources project in an empty folder): a hook that rewrites gh output would bias the gh condition.
CONDITIONS = {
    "gh": ({}, "Bash", ["Bash(gh:*)"]),
    "mcp-eager": ({"github": {"command": GITHUB_MCP_CMD[0], "args": GITHUB_MCP_CMD[1:]}}, "", ["mcp__github__*"]),
    "mcp-deferred": ({"github": {"command": GITHUB_MCP_CMD[0], "args": GITHUB_MCP_CMD[1:]}}, "ToolSearch", ["mcp__github__*", "ToolSearch"]),
}


def mcp_footprint(cmd):
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def call(i, method, params):
        p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n")
        p.stdin.flush()
        for line in p.stdout:
            m = json.loads(line)
            if m.get("id") == i:
                return m["result"]

    info = call(1, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "measure", "version": "0"}})
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
    tools, cursor = [], None
    while True:
        r = call(2, "tools/list", {"cursor": cursor} if cursor else {})
        tools += r["tools"]
        cursor = r.get("nextCursor")
        if not cursor:
            break
    p.terminate()
    # what a client sends the model: name, description, input schema (icons and annotations left out)
    sent = [{k: t[k] for k in ("name", "description", "inputSchema") if k in t} for t in tools]
    size = len(json.dumps(sent, separators=(",", ":")))
    print(f"{info['serverInfo'].get('name')} {info['serverInfo'].get('version')}: {len(tools)} tools, {size} characters "
          f"of name + description + input schema (about {size // 4} tokens at 4 chars/token)")


def cli_vs_mcp(out, runs):
    out.mkdir(parents=True, exist_ok=True)
    cwd = out / "cwd"
    cwd.mkdir(exist_ok=True)
    base = ["--model", "sonnet", "--output-format", "stream-json", "--verbose", "--no-session-persistence",
            "--setting-sources", "project", "--strict-mcp-config"]
    if not (out / "baseline.jsonl").exists():  # no tool, no server: the floor every condition adds to
        (out / "mcp-none.json").write_text(json.dumps({"mcpServers": {}}))
        with (out / "baseline.jsonl").open("w") as f:
            subprocess.run(["claude", "-p", "Reply with OK.", *base, "--mcp-config", str(out / "mcp-none.json"), "--tools", ""],
                           cwd=cwd, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.DEVNULL, timeout=600)
    for run in range(1, runs + 1):
        for tid, (prompt, _) in GITHUB_TASKS.items():
            for cond, (servers, builtin, allowed) in CONDITIONS.items():
                dest = out / f"{cond}-{tid}-{run}.jsonl"
                if dest.exists():
                    continue
                cfg = out / f"mcp-{cond}.json"
                cfg.write_text(json.dumps({"mcpServers": servers}))
                cmd = ["claude", "-p", prompt, *base, "--mcp-config", str(cfg), "--tools", builtin, "--allowedTools", *allowed]
                with dest.open("w") as f:
                    subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.DEVNULL, timeout=600,
                                   env=os.environ)
                print(dest.name, flush=True)


def cli_vs_mcp_report(out):
    def tokens(u):
        return u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)

    if (out / "baseline.jsonl").exists():
        msgs = [json.loads(line) for line in (out / "baseline.jsonl").read_text().splitlines() if line.startswith("{")]
        print(f"baseline (no tool, no server): first request {tokens(next(m['message']['usage'] for m in msgs if m.get('type') == 'assistant'))} input tokens\n")
    rows = {}
    for f in sorted(out.glob("*-g*-*.jsonl")):
        cond, tid, run = f.stem.rsplit("-", 2)
        msgs = [json.loads(line) for line in f.read_text().splitlines() if line.startswith("{")]
        res = next((m for m in msgs if m.get("type") == "result"), None)
        if not res:
            continue
        calls = [c["name"] for m in msgs if m.get("type") == "assistant" for c in m["message"]["content"] if c["type"] == "tool_use"]
        prefix = "Bash" if cond == "gh" else "mcp__github__"
        path_ok = any(c.startswith(prefix) for c in calls)
        results = [c for m in msgs if m.get("type") == "user" and isinstance(m["message"]["content"], list)
                   for c in m["message"]["content"] if c.get("type") == "tool_result"]
        rows.setdefault((cond, tid), []).append({
            "run": int(run), "ok": path_ok and all(s in (res.get("result") or "") for s in GITHUB_TASKS[tid][1]),
            "path": path_ok, "requests": len({m["message"]["id"] for m in msgs if m.get("type") == "assistant"}),
            "first": tokens(next(m["message"]["usage"] for m in msgs if m.get("type") == "assistant")),
            "total": tokens(res["usage"]), "result": sum(len(json.dumps(c.get("content"))) for c in results),
            "cost": res.get("total_cost_usd") or 0})
    # cost depends on what an earlier run left in the 1-hour prompt cache: run 1 and later runs are shown apart
    print("| Condition | Task | Correct | Requests | First request (input tokens) | Input tokens, total | Tool results (characters) | Cost USD, run 1 | Cost USD, later runs (mean) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for (cond, tid), rs in sorted(rows.items(), key=lambda kv: (kv[0][1], list(CONDITIONS).index(kv[0][0]))):
        mean = lambda k, sel=rs: sum(r[k] for r in sel) / len(sel)
        later = [r for r in rs if r["run"] > 1] or rs
        print(f"| {cond} | {tid} | {sum(r['ok'] for r in rs)}/{len(rs)} | {mean('requests'):.1f} | {mean('first'):.0f} | {mean('total'):.0f} | "
              f"{mean('result'):.0f} | {next((r['cost'] for r in rs if r['run'] == 1), 0):.4f} | {mean('cost', later):.4f} |")
    bad = [(c, t) for (c, t), rs in rows.items() if not all(r["path"] for r in rs)]
    if bad:
        print(f"\nruns that did not use their condition's tools: {bad}")


def listing(names, lib):
    return "\n".join(f"- {n}: {lib[n]['description']}" for n in names)


def weight(names, lib):
    return sum(len(n) + len(lib[n]["description"]) for n in names)


def detect_names(conf, setups):
    return list(dict.fromkeys(conf["base"] + [n for s in setups for n in conf["setups"][s]["skills"]]))


def main(argv):
    lib = {n: m for n, m in skills.library().items() if m["routable"]}
    conf = json.loads((ROOT / "setups.json").read_text())
    if argv[0] == "footprint":
        full = weight(lib, lib)
        print(f"full catalogue: {len(lib)} skills, {full} characters (about {full // 4} tokens at 4 chars/token)")
        sizes = [weight(detect_names(conf, t[1]), lib) for t in TASKS.values()]
        n = [len(detect_names(conf, t[1])) for t in TASKS.values()]
        print(f"detect list, {len(TASKS)} tasks: {min(n)} to {max(n)} skills, {min(sizes)} to {max(sizes)} characters (mean {sum(sizes) // len(sizes)}, about {sum(sizes) // len(sizes) // 4} tokens)")
        print(f"mean ratio: {full / (sum(sizes) / len(sizes)):.1f} times less with detect")
    elif argv[0] == "prompts":
        out = Path(argv[1])
        out.mkdir(parents=True, exist_ok=True)
        head = ("You choose skills for a coding agent. For the task, give the skill or skills from the list below to load "
                "(one or two at most, or none if none fits). Answer only with JSON: {\"t1\": [\"name\"], ...}. "
                "Use no tool and read no file: answer from this text only.\n\nAvailable skills:\n")
        for i, t in TASKS.items():  # same prompt in both conditions: only the skill list changes
            for cond, names in (("catalogue", list(lib)), ("detect", detect_names(conf, t[1]))):
                (out / f"{cond}-{i}.txt").write_text(head + listing(names, lib) + f"\n\nTask:\n{i}: {t[0]}")
    elif argv[0] == "score":
        for f in sorted(Path(argv[1]).glob("*.json")):
            ans = json.loads(f.read_text())
            hit = sum(bool(set(ans.get(i, [])) & t[2]) for i, t in TASKS.items())
            extra = sum(len(set(ans.get(i, [])) - t[2]) for i, t in TASKS.items())
            print(f"{f.stem}: {hit}/{len(TASKS)} tasks with a correct skill, {extra} extra skills in total")
    elif argv[0] == "mcp-footprint":
        mcp_footprint(argv[2:] if argv[1:2] == ["--"] else argv[1:])
    elif argv[0] == "cli-vs-mcp":
        cli_vs_mcp(Path(argv[1]), int(argv[2]))
    elif argv[0] == "cli-vs-mcp-report":
        cli_vs_mcp_report(Path(argv[1]))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["help"]))
