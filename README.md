# Module 14: Full-Stack Calculation BREAD Web Application

A JWT-secured FastAPI and PostgreSQL web application featuring complete front-end and back-end BREAD (Browse, Read, Edit, Add, Delete) functionality for arithmetic calculations, automated Playwright E2E testing, and CI/CD deployment to Docker Hub.

## Features
- **Authentication:** User registration and JWT-based login (`/users/register`, `/users/login`, `/register`, `/login`).
- **Calculation BREAD API & UI:** Protected endpoints (`/calculations/`) and interactive Tailwind/JavaScript dashboard (`/dashboard`) supporting Add, Browse, Read, Edit, and Delete for `add`, `sub`, `multiply`, and `divide` operations.
- **Automated Testing:** Unit, API integration, and Playwright end-to-end browser tests covering positive user journeys, invalid inputs, unauthorized access, and cross-user isolation.
- **CI/CD Pipeline:** Automated PostgreSQL testing and Docker Hub image deployment via GitHub Actions (`.github/workflows/ci-cd.yml`).

## Docker Hub Repository
- **Docker Hub Image:** https://hub.docker.com/r/ramiyamamataj/module14-bread
- **Docker Hub Tags:** https://hub.docker.com/r/ramiyamamataj/module14-bread/tags

## Running Locally
1. Start the PostgreSQL database and FastAPI web containers:
   ```bash
   docker compose up -d --build
