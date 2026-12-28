# Other Tools

## Project tooling

When available, use uv to manage dependencies, Ruff to lint and format, and ty to check types. Consider enabling Ruff's FastAPI rules.

## HTTPX2

Prefer HTTPX2 for outbound HTTP requests. Use `httpx2.Client` for synchronous calls and `httpx2.AsyncClient` for asynchronous calls. For existing HTTPX code, see [migrating clients and tests](upgrading.md#migrate-http-clients-and-tests-from-httpx-to-httpx2).
