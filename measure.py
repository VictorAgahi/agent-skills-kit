#!/usr/bin/env python3
"""Library measurements (reproducible, standard library only).

  measure.py footprint            fixed weight of descriptions: the whole catalogue against the detect list
  measure.py prompts DIR          write the prompts of the selection trial (full catalogue against the detect list)
  measure.py score DIR            score the answers DIR/<condition>-<n>.json ({"t1": ["skill", ...], ...})

Weight is a character count; 4 characters per token is an approximation, not a measurement.
The selection trial only measures choosing a skill from the descriptions, with few tasks: an order of magnitude."""
import json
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
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["help"]))
