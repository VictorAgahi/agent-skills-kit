---
name: release-please
description: 'Use when the user wants to automate releases, versioning or changelogs with GitHub Actions; set up or configure release-please (pipelines, pre-releases, monorepos); write release-please-compatible Conventional Commits; tag versions or publish to npm, PyPI, crates.io, Maven or Docker automatically; or troubleshoot why a release PR wasn''t created — even without naming release-please ("automate my npm releases", "semver automation", "pre-release workflow").'
tags: infra, process
---

# release-please

[release-please](https://github.com/googleapis/release-please) reads Conventional Commits on the default branch, keeps a Release PR with the version bump and changelog up to date, and creates the tag and GitHub Release when that PR is merged; a separate job then publishes.

## Writing a commit message

Ask what changed and why (unless already said), pick the type from the table below and say why it fits, draft header, body and footers, and let the user approve. A breaking change always gets a `BREAKING CHANGE:` footer with the migration impact.

## Setting up a pipeline

An existing `.github/workflows/release.yml`: read it, compare with `references/workflow-templates.md`, and propose targeted fixes rather than a rewrite (usual gaps: no concurrency group, publish not gated on `release_created`, no idempotent publish check, broad permissions).

1. **Release type** from the manifest: `package.json` node, `pyproject.toml`/`setup.py` python, `pom.xml` java, `go.mod` go, `Cargo.toml` rust, `*.gemspec` ruby, `composer.json` php, `pubspec.yaml` dart, `mix.exs` elixir, `Chart.yaml` helm. Several at the root: ask which is primary; none: `simple`.
2. **Ask only what context does not answer**: monorepo? default branch (`main`)? manual pre-releases? where to publish (npm, GitHub Packages, PyPI, Maven Central, crates.io, Docker, none)? current version (from the manifest, else `0.0.0`)?
3. **Generate three files** from the matching section of `references/workflow-templates.md` (Node to npm or GitHub Packages, Python to PyPI with trusted publishers, Java to Maven Central, Go, Rust, Docker, monorepo, pre-release):
   - `release-please-config.json`: `packages."."` with `release-type`, `changelog-path`, `bump-minor-pre-major: true`; a monorepo gets one entry per package path, each with a `component` name used as the commit scope.
   - `.release-please-manifest.json`: `{".": "<current released version>"}`, every package path listed.
   - `.github/workflows/release.yml`, adapted: real default branch, runtime versions, registry secrets.

Options most often set (under `packages.<path>`): `release-type` (required); `bump-minor-pre-major` (while < 1.0.0, breaking bumps minor); `bump-patch-for-minor-pre-major` (while < 1.0.0, `feat` bumps patch); `include-v-in-tag` (default `true`); `extra-files` (other files carrying the version). Everything else: `references/config-options.md`.

## Workflow rules

- **Publish is a separate job**, `needs:` the release-please job and gated on `needs.<job>.outputs.release_created == 'true'`; never publish inside the release-please job.
- **Idempotent publish**: check whether the version already exists in the registry before publishing, so re-runs do not fail (template in `references/workflow-templates.md`).
- **Concurrency** `cancel-in-progress: false`: a cancelled release leaves tags without releases or inconsistent PRs.
- **Permissions per job**, least privilege: `contents: write` and `pull-requests: write` for release-please; `packages: write` or `id-token: write` only on the publish job that needs it.
- **Actions pinned by SHA** with a `# vX` comment.
- **Squash merges** with the PR title as commit message, so each PR is one conventional commit.
- **Existing project**: set the manifest to the current version, merge the setup with a `chore:` commit, or force a starting version with `Release-As: x.y.z`.

## Commit conventions

`<type>(<scope>): <description>`, imperative, lowercase, no final period ([Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)).

| Type | Bump |
|---|---|
| `feat` | minor |
| `fix`, `deps` | patch |
| `refactor`, `perf`, `test`, `docs`, `style`, `chore`, `build`, `ci` | none on their own |

`!` after the type or a `BREAKING CHANGE:` footer bumps major (minor while < 1.0.0 with `bump-minor-pre-major`). `Release-As: x.y.z` forces a version. Decision tree, scopes, examples and anti-patterns: `references/commit-conventions.md`.

## Troubleshooting

- **No Release PR**: no releasable commit (`feat`, `fix`, `deps`) since the last release; commits on another branch than the trigger; config or manifest missing or invalid JSON; permission errors in the Actions log.
- **Wrong bump**: a `chore:` that should have been `fix:`, or an unexpected `BREAKING CHANGE:` footer; override with `Release-As`.
- **Pre-releases** run from `workflow_dispatch`, not on push, append the identifier (`1.2.3-alpha.1`) and publish under the `next` tag, `latest` staying for stable; use the pre-release template.
- **Tokens**: the default `GITHUB_TOKEN` covers release PRs and releases, and GitHub Packages with `packages: write`; external registries need their own secret (`NPM_TOKEN`); PyPI uses trusted publishers, not API tokens.
