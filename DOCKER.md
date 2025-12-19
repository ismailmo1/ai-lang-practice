# Docker Setup

This document explains how to run the Applied Computing application using Docker and Docker Compose.

## Prerequisites

- Docker installed on your system
- Docker Compose (included with Docker Desktop)
- For macOS users using Colima, ensure it's running: `colima start`

## Quick Start

1. **Build and start all services:**
   ```bash
   docker compose up --build
   ```

2. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

3. **Stop the services:**
   ```bash
   docker compose down
   ```

## Configuration

### Environment Variables

The backend service supports the following environment variables (configured in `docker-compose.yml`):

- `DATABASE_URL`: Path to the SQLite database (default: `sqlite:////data/irregular_verbs.db`)
- `USE_STUB_SERVICE`: Whether to use stub service for testing (default: `true`)
- `OPENAI_API_KEY`: OpenAI API key (required if `USE_STUB_SERVICE=false`)
- `OPENAI_MODEL_NAME`: OpenAI model to use (default: `gpt-3.5-turbo`)

To use OpenAI instead of the stub service:
1. Create a `.env` file in the root directory
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your-key-here
   ```
3. Update `docker-compose.yml` to set `USE_STUB_SERVICE=false`

### Data Persistence

The SQLite database is stored in a Docker volume named `backend-data`. This ensures your data persists even when containers are stopped or removed.

To view the volume:
```bash
docker volume inspect applied-computing_backend-data
```

To remove the volume (this will delete all data):
```bash
docker compose down -v
```

## Docker Commands

### Building

Build images without starting containers:
```bash
docker compose build
```

Build a specific service:
```bash
docker compose build backend
docker compose build frontend
```

### Running

Start services in detached mode (background):
```bash
docker compose up -d
```

View logs:
```bash
docker compose logs -f
```

View logs for a specific service:
```bash
docker compose logs -f backend
docker compose logs -f frontend
```

### Stopping

Stop containers without removing them:
```bash
docker compose stop
```

Stop and remove containers:
```bash
docker compose down
```

Stop and remove containers, volumes, and images:
```bash
docker compose down -v --rmi all
```

### Troubleshooting

Check service status:
```bash
docker compose ps
```

Restart a specific service:
```bash
docker compose restart backend
```

Execute commands in a running container:
```bash
docker compose exec backend /bin/bash
docker compose exec frontend /bin/sh
```

View resource usage:
```bash
docker stats
```

## Architecture

- **Backend**: Python FastAPI application running on port 8000
- **Frontend**: React application served by Nginx on port 3000
- **Database**: SQLite stored in a persistent Docker volume
- **Network**: Both services communicate via a bridge network named `app-network`

## Health Checks

The backend service includes a health check that:
- Checks the `/docs` endpoint every 30 seconds
- Waits 40 seconds before starting checks (startup period)
- Retries 3 times before marking as unhealthy

The frontend waits for the backend to be healthy before starting.
