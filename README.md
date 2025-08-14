# Metabase + Postgres Docker Setup

This project provides a simple setup to run [Metabase](https://www.metabase.com/) with a [PostgreSQL](https://www.postgresql.org/) database using Docker Compose.

## Getting Started

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

### Quick Start
1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd metabase-postgres
   ```
2. **Start the services:**
   ```bash
   docker-compose up -d
   ```
4. **Access Metabase:**
   - Open your browser and go to [http://localhost:3000](http://localhost:3000)

## Configuration
- The default Postgres credentials and database name are set in `docker-compose.yaml`.
- To get into metabase use test@user.com with metabase123 as the password

## Stopping the Services
```bash
docker-compose down
```