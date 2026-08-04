# Docker Compose IT Asset Management

A simple DevOps project demonstrating how to deploy a multi-container application using Docker Compose.

## Project Overview

This project consists of three services:

- Flask Backend API
- PostgreSQL Database
- Nginx Reverse Proxy

Everything is orchestrated using Docker Compose.

---

## Architecture

```
                Client
                   |
                   |
              Port 80
                   |
              +---------+
              | Nginx   |
              +---------+
                   |
             Port 5000
                   |
          +----------------+
          | Flask Backend  |
          +----------------+
                   |
             PostgreSQL
              Port 5432
```

---

## Technologies Used

- Docker
- Docker Compose
- Python Flask
- PostgreSQL
- Nginx
- REST API

---

## Features

- Multi-container deployment
- Reverse proxy using Nginx
- PostgreSQL database
- Docker health checks
- Persistent database volume
- REST API endpoints

---

## Project Structure

```
docker-compose-it-assets/
│
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── nginx/
│   └── default.conf
│
├── docker-compose.yml
│
└── README.md
```

---

## API Endpoints

### Health Check

```
GET /
```

Response

```json
{
  "message": "IT Asset Management API is running!"
}
```

---

### Get Assets

```
GET /assets
```

---

### Create Asset

```
POST /assets
```

Example

```json
{
  "name": "Dell Laptop",
  "category": "Laptop"
}
```

---

## Running the Project

Clone the repository

```bash
git clone https://github.com/timmerjamshed/docker-compose-it-asset-management.git
```

Go into the project

```bash
cd docker-compose-it-assets
```

Run

```bash
docker compose up -d --build
```

Check containers

```bash
docker compose ps
```

---

## Verify

Open

```
http://YOUR_PUBLIC_IP
```

or

```
curl http://YOUR_PUBLIC_IP/assets
```

---

## Health Checks

The PostgreSQL container includes Docker health checks to ensure the backend starts only after the database is ready.

---

## Learning Outcomes

This project helped demonstrate:

- Docker image creation
- Docker Compose orchestration
- Multi-container applications
- Reverse proxy configuration
- Container networking
- Persistent storage
- Docker health checks
- Basic DevOps deployment practices

---

## Author

**Timmer Jamshed**

DevOps Engineer | Cloud Enthusiast

GitHub

https://github.com/timmerjamshed
