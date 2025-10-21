# AH03 – Intelligent Web Scraping – Structured Data Crawler

This repository contains the groundwork for an intelligent web-scraping system
that will crawl structured-data websites, persist information in MongoDB, and
serve the processed results through a Streamlit user interface. The initial
milestone focuses on providing a reproducible Docker-based development
environment.

## Current milestone: Docker skeleton

The `docker-compose` stack included in this branch provisions the following
services:

| Service | Purpose | Default Port |
| ------- | ------- | ------------ |
| `app` | Python 3.11 environment with Scrapy, BeautifulSoup, Streamlit, and data tooling. Performs health checks against MongoDB and Redis at startup. | 8501 |
| `mongodb` | Primary database for storing crawled data. | 27017 |
| `mongo-express` | Web UI for exploring MongoDB databases and collections. | 8081 |
| `redis` | Key-value store for caching/logging and future scheduling features. | 6379 |
| `redis-commander` | Browser-based dashboard to inspect Redis keys. | 8082 |

> **Note:** Default credentials are intended for local development. Update them
> before deploying anywhere else.

## Getting started

1. **Install prerequisites**
   * [Docker Engine](https://docs.docker.com/engine/install/)
   * [Docker Compose plugin](https://docs.docker.com/compose/install/)

2. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env to adjust passwords, ports, and service names as needed.
   ```

3. **Launch the stack**
   ```bash
   docker compose up --build
   ```

   The application container waits until MongoDB and Redis are reachable before
   idling. You can use it as an interactive workspace:
   ```bash
   docker compose exec app bash
   ```

4. **Access the dashboards**
   * Mongo Express: <http://localhost:8081>
   * Redis Commander: <http://localhost:8082>

5. **Stop the stack**
   ```bash
   docker compose down
   ```

## Project structure

```
.
├── docker
│   └── app
│       ├── Dockerfile       # Builds the Python runtime with the project dependencies
│       └── entrypoint.sh    # Loads .env values and runs the Python health checks
├── docker-compose.yml       # Orchestrates the application + data services
├── requirements.txt         # Python dependencies for development
├── src
│   └── app
│       ├── __init__.py
│       └── main.py          # Performs MongoDB/Redis health checks on startup
├── .dockerignore
├── .env.example             # Sample environment configuration for docker-compose
└── README.md
```

## Next steps

Future milestones will build on this foundation by adding the Scrapy spiders,
parsers powered by BeautifulSoup, persistence layers for MongoDB, analytics
pipelines, and the Streamlit-based UI.
