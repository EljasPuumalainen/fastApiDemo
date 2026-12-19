# FastAPI learning project

A learning repository for FastAPI, Docker, and using Nginx as a reverse proxy

## Architecture

All services run in the docker compose network `proxy-net`. Nginx (`proxy`) routes each subpath to the right container (DNS via `resolver 127.0.0.11`, Every service listens on port `8000` inside its container).

|Path|Service|Purpose
|---|---|---
|`/basicDemo/`| `basicDemo`| Basics of FastAPI|
|`/externalApi/`|`externalApi`| Using an external API with FastAPI|
|`/selfMadeApi/`|`selfMadeApi`| Using a database as an API with FastAPI| 

Each service sets `root_path` to its prefix and `openapi_url="/openapi.json"`
so the docs work behind the proxy.

### Sample data
`selfMadeApi` starts with 20 example todos already in database, so you can try endpoints right away. To reset the data to its initial state:

```bash
docker compose down -v
docker compose up --build
```

## How to run 

1. Copy the example env file and change the password (in both `POSTGRES_PASSWORD` and `DATABASE_URL`):

```bash
cp src/fastapidemo/selfMadeApiDemo/.env.example src/fastapidemo/selfMadeApiDemo/.env
```

2. Start the containers:

```bash
docker compose up --build
```

### Docs for each service

copy paste these URLs
`http://localhost/basicDemo/docs`
`http://localhost/externalApi/docs`
`http://localhost/selfMadeApiDemo/docs`

## Technologies
- Docker 29.10.2 / Docker Compose
- uv 0.12.19
- FastAPI
- Nginx

## Currently under progress 
- Writing tests
    - [x] basicDemo 
    - [ ] selfMadeApi 
    - [ ] externalApi

## Future improvements / going to do
- [ ] HTTPS support in Nginx (port 443 is not in use yet)
- [ ] Make Nginx resolve container names at runtime, so a restarted container doesn't break routing
- [ ] Remove the published Postgres port
- [ ] Add tests 
- [ ] Improve overall fault tolerance
    - [ ] Handle database errors
    - [ ] Return clear HTTP errors
- [ ] GitHub Actions
    - [ ] Run tests on every push
- [ ] Remove unnecessary libraries from requirements.txt
- [ ] Full stack demo with FastAPI and some frontend development framework (not decided yet)
