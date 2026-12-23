---
name: fastapi
description: FastAPI best practices and conventions. Use when working with FastAPI APIs, Pydantic models, dependencies, streaming responses including Server-Sent Events (SSE), and serving frontend apps. Keeps FastAPI code clean and up to date with the latest features and patterns.
tags: backend
---

# FastAPI

Official FastAPI conventions. Several features below are recent (`max_body_size`, `app.frontend()`, `Depends(max_concurrency=...)`, `fastapi.sse`, native OpenTelemetry): check the installed FastAPI version before using them. Upgrading existing code: [upgrade guide](references/upgrading.md), old pattern to new pattern while keeping the behavior clients rely on.

## CLI

`fastapi dev` (localhost, reload) and `fastapi run` (production). Declare the entrypoint in `pyproject.toml` (`[tool.fastapi]` `entrypoint = "my_app.main:app"`); only if that is not possible or not wanted, pass the path (`fastapi dev my_app/main.py`).

## Declarations

- **`Annotated` everywhere** for parameters (`Path`, `Query`, `Header`...) and dependencies; give each dependency a reusable alias unless asked not to:
  ```python
  CurrentUserDep = Annotated[dict, Depends(get_current_user)]

  @app.get("/items/{item_id}")
  async def read_item(
      item_id: Annotated[int, Path(ge=1)],
      user: CurrentUserDep,
      q: Annotated[str | None, Query(max_length=50)] = None,
  ): ...
  ```
- **No `...` (Ellipsis)** as a default for required parameters or model fields: a field without a default is required (`price: float = Field(gt=0)`).
- **No Pydantic `RootModel`**: use plain annotations (`items: Annotated[list[int], Field(min_length=1), Body()]`); FastAPI builds the `TypeAdapter`. Details: [Pydantic reference](references/pydantic.md).
- **Parameter models**: `Query`, `Header`, `Cookie` and `Form` accept multiple models and optional groups: [parameter models](references/parameter-models.md).
- **One HTTP operation per function**: separate `@app.get` and `@app.post` handlers.

## Responses

- Declare a return type (`-> Item`): it validates, filters out sensitive fields, documents, and serializes on the Rust side. Use `response_model` only when the public schema differs from what you return. [Responses reference](references/responses.md).
- Never `ORJSONResponse` or `UJSONResponse` (deprecated): the return type already gives fast serialization.

## Routers

Put `prefix`, `tags` and shared `dependencies=[Depends(...)]` on the `APIRouter` itself, not in `include_router()`. More patterns: [path operations](references/path-operations.md).

## Dependencies

Use a dependency when logic cannot live in Pydantic validation, touches external resources, needs cleanup with `yield`, or is shared. Shared ones go at router level. When concurrent calls could exhaust a shared resource, `Depends(max_concurrency=...)` ([choosing and sharing the limit](references/dependencies.md#limit-dependency-concurrency)). A client or pool shared across requests is a `yield` dependency with `scope="lifespan"` (opened once per worker, closed at shutdown), not `app.state` or a global. Other `yield` scopes and class dependencies: [dependencies reference](references/dependencies.md).

## Async vs sync

`async def` only when certain everything inside is async-compatible and non-blocking. In doubt, plain `def`: it runs in a threadpool. Blocking code inside `async def` works but heavily hurts performance. Same rule for dependencies. To mix, use what the project already has (AnyIO, Starlette's `run_in_threadpool()`, asyncio).

## Request body limits

`max_body_size` on `FastAPI(...)`, `APIRouter(...)` or a path operation limits total received bytes (files and multipart overhead included; a Content-Length check is no substitute). More specific limits raise or lower the default; `None` inherits, `0` allows only an empty body; with no limit configured, bodies are unlimited. Middleware reading the body before routing uses the app limit, even if an endpoint allows more. `form_limits` (`max_fields`, `max_files`, `max_part_size` for text fields) configures form parsing, each key inheriting separately. [Docs](https://fastapi.tiangolo.com/advanced/request-body-limits/).

## Streaming

SSE: `response_class=EventSourceResponse` and `yield` from the endpoint:
```python
from fastapi.sse import EventSourceResponse, ServerSentEvent

@app.get("/events", response_class=EventSourceResponse)
async def stream_events() -> AsyncIterable[ServerSentEvent]:
    yield ServerSentEvent(data={"status": "started"}, event="status", id="1")
```
Plain objects become JSON `data:` fields; `ServerSentEvent` controls `event`, `id`, `retry`, `comment`; `raw_data` for pre-formatted strings. JSON Lines and bytes (`StreamingResponse`): [streaming reference](references/streaming.md).

## Frontend and clients

- Built frontend (Vite, Astro, Angular, Svelte, Vue...): `app.frontend("/", directory="dist")`, or `router.frontend()` under a router prefix, instead of mounting `StaticFiles`. These routes are low priority: API routes match first, then files and the client-side routing fallback.
- API clients: reuse the project's generated SDK; generate new ones from the OpenAPI schema, regenerate when it changes, never hand-edit generated files ([docs](https://fastapi.tiangolo.com/advanced/generate-clients/)).

## OpenTelemetry

Prefer native support: `fastapi[standard]` (SDK and HTTP/protobuf exporters), `FASTAPI_OTEL_AUTO_CONFIGURE=true`, `OTEL_SERVICE_NAME`, `OTEL_EXPORTER_OTLP_ENDPOINT` (collector base URL), `OTEL_EXPORTER_OTLP_HEADERS` if authenticated. Providers set up by another library are reused. Custom setup: `FastAPI(telemetry={...})`. [Tutorial](https://fastapi.tiangolo.com/advanced/opentelemetry/).

## Tooling

uv, Ruff and ty for packages, lint, types and format; HTTPX2 (`httpx2`) for new outgoing HTTP code; it defines types distinct from `httpx`, so migrate clients, exception handlers and test doubles together: [other tools](references/other-tools.md).
