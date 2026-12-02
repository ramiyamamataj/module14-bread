# Module 14: Full-Stack Calculation BREAD Web Application

A JWT-secured FastAPI and PostgreSQL web application featuring complete front-end and back-end BREAD (Browse, Read, Edit, Add, Delete) functionality for arithmetic calculations, automated Playwright E2E testing, and CI/CD deployment to Docker Hub.

## Features
- **JWT User Authentication:** User registration (`/users/register`), JSON login (`/users/login`), and OAuth2 token authentication (`/users/token`).
- **Calculation BREAD API & UI:**
  - **Browse (`GET /calculations` & `/dashboard`):** View all calculations owned by the authenticated user.
  - **Read (`GET /calculations/{id}` & `/dashboard/view/{id}`):** Inspect individual calculation details and timestamps.
  - **Edit (`PUT /calculations/{id}` & `/dashboard/edit/{id}`):** Update operation types or operands with live JavaScript preview and database recomputation.
  - **Add (`POST /calculations`):** Create new addition, subtraction, multiplication, or division records with client-side and server-side validation.
  - **Delete (`DELETE /calculations/{id}`):** Remove calculation records cleanly without affecting other data.

## Docker Hub Repository
- **Docker Hub Image:** https://hub.docker.com/r/ramiyamamataj/module14-bread

## Local Setup & Testing Instructions
1. Start the FastAPI web service and PostgreSQL database containers:
   ```bash
   docker compose up -d --build
