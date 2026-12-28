# Love Calculator - Docker & Docker Compose Assignment

**Docker Hub Repository:** https://hub.docker.com/r/johnson47369/love-calculator

## 1. What This Application Does
A Python Flask web application that calculates love compatibility scores between two names and stores calculation history persistently inside a Redis database.

## 2. How to Build and Run It
```bash
docker build -t johnson47369/love-calculator:latest .
docker run -d -p 5000:5000 johnson47369/love-calculator:latest
```

## 3. How the Docker Volume Works
A named Docker volume (`love-data`) is mounted to `/data` inside the `redis` container with append-only persistence enabled (`--appendonly yes`). Even when containers are stopped, restarted, or removed, stored calculation history remains intact on the host volume.

## 4. How Containers Communicate
Both `web` and `redis` services connect to a custom bridge network (`love-net`). Docker's embedded DNS resolves the service name `redis` directly to the database container's internal IP address on port `6379`.

## 5. How to Start Using Docker Compose
```bash
docker-compose -f compose.yaml up -d --build
```
Open `http://localhost:5000` in your browser to use the app.
