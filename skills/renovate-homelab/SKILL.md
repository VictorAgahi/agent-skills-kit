---
name: renovate-homelab
description: Renovate for an infrastructure or home-lab repository - pinned versions everywhere (Actions by SHA, images by digest, providers and collections exact), a 3-day cooldown, automerge only where nothing applies on merge, regex managers for files Renovate does not parse (Kamal deploy.yml, machines.yaml, Ansible vars). Use when adding or changing a renovate.json, pinning a dependency, or reviewing a Renovate PR in an IaC repo.
tags: infra, security
---

# Renovate for a home lab

Goal: every version is pinned, and a bot proposes every bump. Pinning without a bot leaves the versions to rot. A bot without pinning lets upstream change your infra silently.

Main source: dixneuf19/renovate-presets `default.json` at 9e41d718f0730b7c329395057124d7f296fae2d6 (Apache-2.0). Its rules are paraphrased below with their reasons. A reference config is in `references/renovate.json`.

## Before writing the config

1. Inventory what carries a version: `.github/workflows/*` (`uses:`), Dockerfiles (`FROM`), tofu `required_providers`, Ansible `requirements.yml`, Kamal `config/*.yml` (`image:` of accessories), and pinned tool versions in vars files.
2. Say what happens on merge for each one. A merge that deploys or applies on its own (GitOps sync, auto-apply) must not be automerged for anything that can recreate a VM or cut access. A merge followed by a manual `kamal deploy` / `tofu apply` can be automerged, provided CI validates.
3. Ask the user to choose the runner: the Mend Renovate GitHub App, which is free, needs no infra and works on private repos; or self-hosted Renovate (a timer on a runner VM) when private registries or local secrets are needed.

## Baseline (from the preset, with the reason for each rule)

- `extends: ["config:best-practices", "helpers:pinGitHubActionDigestsToSemver"]`. best-practices pins Docker digests and Action SHAs. The helper writes `@<sha> # v7.0.1` so a human can still read the version.
- `minimumReleaseAge: "3 days"`. A cooldown against hijacked releases, which are usually pulled within hours. Without a lockfile cooldown, uv uses `[tool.uv] exclude-newer = "3 days"` for the same purpose.
- `osvVulnerabilityAlerts: true`. Security fixes still come through quickly.
- Pin and pinDigest updates get `minimumReleaseAge: null` and automerge. A pin freezes what is already running, so waiting only prolongs the unpinned state.
- `docker` datasource outside Docker Hub (ghcr.io, quay.io, lscr.io, registry.k8s.io, mcr, public.ecr): `minimumReleaseAgeBehaviour: "timestamp-optional"`. These registries return no timestamp, and the default leaves updates pending forever. The preset cites renovate#37196, #38656 and #39064 (unverified here).
- 0.x minor bumps are not automerged. Match them with `matchCurrentVersion: "/^0\\./"`, not `"<1.0.0"`: docker versioning implements a range as equality, so the range never matches. `bpg/proxmox` is 0.x, so this rule covers it.
- A digest-only Action update (version unchanged) is never automerged. The tag was force-pushed, as in the tj-actions/changed-files attack.
- Non-major Action bumps go into one group PR, which cuts the noise.
- Every `packageRules` entry has a `description` that says why it exists. A pin without a reason is never revisited.

## Home-lab rules to add

- tofu providers: handled by the native `terraform` manager. Keep exact versions and commit `.terraform.lock.hcl`. Set `automerge: false` for the hypervisor provider: an apply can recreate a VM.
- Ansible collections: handled by the native `ansible-galaxy` manager on `requirements.yml`. Group them, no automerge.
- Kamal: the `image:` of the app itself is built from git, so it has no tag to track. Accessories (postgres, redis, cloudflared) do: use a regex manager on `config/*.yml` that captures `name:tag@sha256:digest`, with an `autoReplaceStringTemplate`: without it, Renovate cannot add a digest to a regex match. `kamal deploy` does not restart accessories, so a bumped accessory runs only after `kamal accessory reboot <name>`: no automerge, the user reboots it. See the reference config.
- A version in any YAML (machines.yaml, group_vars, k0sctl.yaml) gets an annotation on the line above it:
  ```yaml
  # renovate: datasource=github-releases depName=tailscale/tailscale
  tailscale_version: 1.90.2
  ```
  One generic regex manager covers every annotated file.
- Things that must move together, such as a tool version repeated in three files: use `groupName`, plus a CI step that greps that every copy carries the same version.
- An upgrade ladder that forbids skipping a version (Kubernetes distributions, PostgreSQL major): `separateMultipleMinor: true`, `automerge: false`.
- An image whose digest another tool owns (a CD that deploys `:main`): set `enabled: false` on that image, otherwise every deploy opens a PR that is already stale.

## Validate

- `npx --yes --package renovate -- renovate-config-validator renovate.json`.
- Local dry run (needs a read-only GitHub token in the environment, never on the command line): `LOG_LEVEL=debug npx --yes renovate --platform=local --dry-run=lookup`. Check that every expected dependency shows up in the extraction.
- After the merge, read the Dependency Dashboard issue. An expected dependency missing from it means its regex does not match.

## Reviewing a Renovate PR

1. Classify it: pin or digest (low risk), patch or minor (read the release notes), major or 0.x minor (read the migration notes), digest-only Action (suspicious, check the tag history).
2. For infra: run `tofu plan` or `ansible-playbook --check --diff` with the new version before merging. A plan that destroys or replaces a resource is stopped and the user decides.
3. Never edit a Renovate branch to "fix" it. Fix main or the config, and Renovate rebases.

## Not for this skill

GitHub Actions security (gha-security-review), image build strategy (docker-build-strategies).
