---
name: docker-build-strategies
description: Use when writing, reviewing, or optimizing Dockerfiles, even if the user just says their image is too large, their build is slow, or they need to harden a container for production. Covers multi-stage builds, layer caching, .dockerignore, non-root users, and image size optimization.
tags: infra, docker
license: Apache-2.0
compatibility: Requires Docker 23.0+ (BuildKit default). On Docker 20.10–22.x, set DOCKER_BUILDKIT=1 before building.
---

# Docker build strategies

Rules for production Dockerfiles: stages, cache, secrets, non-root, size. Service wiring in `compose.yaml`: skill `docker-compose-patterns`.

## Basics

First line `# syntax=docker/dockerfile:1`. `WORKDIR` before any `COPY` or `RUN`. `ENTRYPOINT` in exec form (`["binary"]`). `EXPOSE` the listening port. `LABEL org.opencontainers.image.source=...`. Base images pinned to a version or digest, never `latest`. Always ship a `.dockerignore` (below).

## Multi-stage builds

With a build step or build-only dependencies: name every stage (`AS build`, `AS runtime`); smallest fitting runtime base (`scratch` for static Go, distroless, alpine, slim); copy only the artifact with `COPY --from=build`; `COPY --link` for stage copies and static files (cache independent of earlier layers). No docs, man pages or debug tools in the runtime image. Per-language patterns (Go, Node, Python, Java): `references/multi-stage-builds.md`; examples in `assets/Dockerfile.go`, `assets/Dockerfile.nodejs`, `assets/Dockerfile.python`.

## Layer caching

Order instructions from least to most frequently changed: dependency manifests and install before the source.
- Bind-mount manifests into a read-only install instead of copying them: `RUN --mount=type=bind,source=package.json,target=package.json --mount=type=bind,source=package-lock.json,target=package-lock.json npm ci` (also `pip install -r`, `go mod download`). `COPY` them if the step writes them back.
- Cache mounts for package managers: Go `--mount=type=cache,target=/go/pkg/mod`; npm `target=/root/.npm`; pip `target=/root/.cache/pip`; apt `--mount=type=cache,target=/var/cache/apt,sharing=locked --mount=type=cache,target=/var/lib/apt,sharing=locked` (no `rm -rf /var/lib/apt/lists/*` needed; `locked` because apt needs exclusive access); apk `--mount=type=cache,target=/etc/apk/cache,sharing=locked apk add ...` without `--no-cache` (per the Alpine wiki, not Docker docs).
- Chain related `RUN` commands with `&&`; keep distinct steps separate for cache granularity.

Invalidation rules and more mounts: `references/layer-caching.md`.

## Build secrets and SSH

Credentials exist only inside the `RUN` that needs them, never in a layer, the build cache or `docker history`.
1. Never pass credentials through `ARG` or `ENV`: both are inspectable in `docker history`.
2. Never `COPY` credential files into the context: `.npmrc`, `.pypirc`, `.netrc`, `pip.conf`, Maven `settings.xml`, `.env`, cloud credentials (`~/.aws/credentials`, `~/.config/gcloud/`, service-account JSON, `~/.azure/`), `~/.vault-token`, `~/.cargo/credentials.toml`, `*.pem`, `*.p12`, `kubeconfig`, SSH keys (`id_rsa`, `id_ed25519`, `id_ecdsa`, `id_dsa`). Intermediate layers and cache keep them even if the final stage does not.
3. Never echo or expand a secret value in a `RUN` (no `echo "$(cat /run/secrets/X)"`, nothing logged with `--progress=plain`): read the mounted file.
4. Registry credentials through a secret mount; `required=true` when the build always needs it (private registry only), `required=false` when public packages suffice:
   ```dockerfile
   RUN --mount=type=secret,id=npmrc,target=/root/.npmrc,required=false \
       --mount=type=cache,target=/root/.npm \
       npm ci --omit=dev
   ```
5. Private Git through `RUN --mount=type=ssh`, filling `known_hosts` in the same `RUN` (`mkdir -p -m 0700 /root/.ssh && ssh-keyscan github.com >> /root/.ssh/known_hosts && git clone ...`). Never `StrictHostKeyChecking=no`. `ssh-keyscan` trusts whatever key is served at build time; for stronger assurance write the provider's published key instead.
6. Build with `docker buildx build --secret id=npmrc,src=<path> --ssh default .`. `--ssh default` exposes every key `ssh-add -l` lists: use a dedicated agent holding only this build's key (`ssh-agent bash`, `ssh-add <key>`, check `ssh-add -l`, build in that shell; a tool that starts a new shell per command loses the agent, so ask the user to run it), or pass an unencrypted deploy key with `--ssh default=<key-file>`.
7. `.dockerignore` exclusions of `.env` and credential files are defense in depth, not the mechanism.

Per-language private registries (npm, pip, Maven, Go `GOPRIVATE`): `references/multi-stage-builds.md`.

## .dockerignore

Exclude `.git/`, `.github/`, `.vscode/`, `.idea/`; `node_modules/`, `__pycache__/`, `.venv/`, `vendor/` when rebuilt in the image; `*.md`, `LICENSE`, `docs/`; build outputs and test artifacts; `.env` and every secret. Template: `assets/dockerignore-example`.

## Non-root user

- Runtime stage: `RUN addgroup --system --gid 1001 appgroup && adduser --system --uid 1001 --ingroup appgroup appuser`.
- `COPY --from=build --chown=appuser:appgroup /app /app`; with `COPY --link`, use the numeric `--chown=1001:1001` (a `--link` layer cannot see users created by earlier `RUN`s).
- `USER appuser` after all file operations, before `ENTRYPOINT`/`CMD`; on distroless, `USER nonroot:nonroot`.

## Verify

`bash "<skill-dir>/scripts/verify-build.sh" [IMAGE_NAME]` from the project root (`<skill-dir>`: absolute path of this skill's folder) builds and reports size and user. Without the script: `docker build -t verify-build-test .`, `docker images verify-build-test`, `docker inspect verify-build-test --format '{{.Config.User}}'`. Manual review runbook: `checks/verification.md`.
