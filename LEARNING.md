# The Python web stack

## Python dependencies

- **[uv](https://docs.astral.sh/uv/guides/projects/)** resolves Python package requirements and manages isolated environments for development, testing and deployment.
- **[Dependency locking](https://docs.astral.sh/uv/concepts/projects/sync/)** keeps package versions consistent across local environments, CI runners and container builds.

## Request handling

- **[Uvicorn](https://fastapi.tiangolo.com/deployment/manually/#asgi-servers)** passes HTTP requests to FastAPI through ASGI, the standard interface between server and application.
- **[FastAPI](https://fastapi.tiangolo.com/features/)** builds on Starlette's routing and middleware, adding request validation and API schema generation.
- **[Jinja](https://fastapi.tiangolo.com/advanced/templates/)** adds optional server-side HTML rendering alongside FastAPI's JSON responses.

## Testing and CI

- **[pytest](https://fastapi.tiangolo.com/tutorial/testing/)** runs endpoint tests that use FastAPI's HTTPX-backed TestClient to call the application without a network server.
- **[GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)** can recreate the environment with uv and run the same suite on pushes and pull requests.

## Containers and services

- **[Docker builds](https://docs.docker.com/build/concepts/dockerfile/)** use a Dockerfile to package the application and its dependencies into an image.
- **[Docker Compose](https://docs.docker.com/compose/intro/compose-application-model/)** runs services on a shared network, combining locally built images with prebuilt ones such as PostgreSQL.

## PostgreSQL and storage

- **[Psycopg](https://www.psycopg.org/psycopg3/docs/) and [psql](https://www.postgresql.org/docs/current/app-psql.html)** connect to the same PostgreSQL server. Psycopg is a Python driver; psql provides interactive SQL access.
- **[Docker volumes](https://docs.docker.com/engine/storage/volumes/)** keep database files independent of the container's lifetime, so a replacement container can reuse the data.
