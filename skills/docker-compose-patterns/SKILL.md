---
name: docker-compose-patterns
description: Use when creating, modifying, or debugging Docker Compose configurations, even if the user just says they need to wire services together, add a database to their stack, or set up a local development environment with multiple containers. Covers service definitions, health checks, dependency ordering, volumes, networks, environment variables, and development overrides.
tags: infra, docker
license: Apache-2.0
compatibility: Requires Docker Compose v2 (compose.yaml format).
---

# Docker Compose patterns

Rules for service wiring in `compose.yaml` and `compose.override.yaml`. Dockerfile internals, build caching and image size: skill `docker-build-strategies`.

## Services

- Canonical file name `compose.yaml` (`docker-compose.yml` is legacy).
- Lowercase role names: `web`, `db`, `cache`, `worker`.
- Pin every image tag; never `latest` or no tag.
- `restart: unless-stopped` for long-running infrastructure and non-development deployments.
- `container_name` only when an external tool needs a fixed name.

## Dependencies and health checks

- `depends_on` with `condition: service_healthy` for anything that must be ready first; a bare `depends_on` only waits for the container to start, not to be ready.
- Every service named with a health condition has a `healthcheck`. Databases always have one, with their native client (`pg_isready`, `redis-cli ping`, `mysqladmin ping`). Start from `interval: 5s`, `timeout: 3s`, `retries: 3`, `start_period: 10s`.
- Distroless, scratch and hardened images have no shell or curl: do not bake tools in, use a healthcheck sidecar sharing the app's network namespace, and point dependents at the sidecar:

```yaml
services:
  api:
    build: {context: ., target: runtime}   # distroless, no healthcheck possible here
  api-health:
    image: curlimages/curl:8.22.0
    network_mode: "service:api"            # localhost is the api container
    entrypoint: ["sleep", "infinity"]      # stays alive so Compose can run the check
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/health"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 45s
    deploy: {resources: {limits: {memory: 32M}}}
  worker:
    depends_on:
      api-health: {condition: service_healthy}
```

Startup strategies and per-database checks: `references/service-dependencies.md`.

## Volumes and networks

- Named volumes for data that must survive recreation (databases, uploads), declared under top-level `volumes:`; bind mounts only for development source sync.
- Never mount the Docker socket unless the service truly needs it.
- The default network suffices for one application; custom (bridge, descriptive names, top-level `networks:`) only to isolate service groups. Details: `references/volumes-and-networks.md`.

## Environment and secrets

- `environment:` for a few non-sensitive values, `env_file:` for long lists.
- Never a secret in `compose.yaml`, and never a plaintext secret in a committed or shared `.env`: follow skill `secrets-hygiene` (sops + age or the project's secrets manager, Docker secrets at run time). `.env` is in `.gitignore`.
- Local defaults through substitution (`${DB_PASSWORD:-postgres}`) are for disposable development data only, never for a reachable deployment.

## Development overrides

- `compose.override.yaml` (loaded automatically) holds bind mounts, debug ports and development variables; production settings stay in the base file.
- Prefer `develop.watch` to manual bind mounts: `action: sync` for source, `rebuild` for dependency files (`package.json`, `requirements.txt`), `sync+restart` for configuration.

## Destructive commands

Before any of these, state exactly which data will be deleted and get explicit confirmation; never as a side effect of debugging, restarting or "cleaning up":
- `docker compose down -v` / `--volumes`: deletes named volumes, database data included.
- `docker volume rm` / `docker volume prune` on the project's volumes. A volume declared `external: true` is not managed by the project (`down -v` leaves it): run `docker volume rm` without `-f` first, after confirmation.
- `docker compose rm -v`: deletes anonymous volumes of removed containers.

To restart or reclaim containers and networks, `docker compose down` (no `-v`) or `docker compose restart` keep named volumes.

## Verify

Validate with `docker compose config --quiet` from the project root, or `bash "<skill-dir>/scripts/verify-compose.sh"` (absolute path of this skill's folder, run from the project root). Plain `docker compose config` prints interpolated secrets: keep `--quiet`. Manual review runbook: `checks/verification.md`. Examples: `assets/compose-web-app.yaml`, `assets/compose-dev-override.yaml`, `assets/bad-vs-good.md` (its section 3 and the default password in `compose-web-app.yaml` predate the secrets rule above, which wins).
