# Deployment Guide

## Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Git
- 2GB available disk space
- Ports 80 and 5000 available

### Deploy in 3 Steps

```bash
# 1. Clone repository
git clone <repository-url>
cd NetworkTrafficSimulation

# 2. Build and start
docker-compose up --build

# 3. Access dashboard
# Open browser to http://localhost
# API available at http://localhost:5000/api
```

## System Requirements

### Minimum Hardware
- CPU: 2 cores
- RAM: 2GB
- Disk: 1GB

### Recommended Hardware
- CPU: 4+ cores
- RAM: 4GB+
- Disk: 2GB+

### Software Requirements
- Docker: 20.10+
- Docker Compose: 1.29+
- Git: 2.30+
- Browser: Modern browser with JavaScript enabled

## Docker Deployment

### Build and Start

```bash
cd NetworkTrafficSimulation

# Build images
docker-compose build

# Start services
docker-compose up -d

# Verify services
docker-compose ps
```

### Access Application

- Web Dashboard: http://localhost
- Backend API: http://localhost:5000/api

### Logs

```bash
# View all logs
docker-compose logs -f

# View specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Stop Services

```bash
# Stop running services
docker-compose stop

# Stop and remove containers
docker-compose down
```

### Restart Services

```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart backend
```

## Local Development Setup

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run API server
python api/app.py
```

Server will start at http://localhost:5000

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Option 1: Simple HTTP server (Python)
python -m http.server 8000

# Option 2: Using Node.js http-server
npx http-server -p 8000
```

Access dashboard at http://localhost:8000

## Configuration

### Network Configuration

Edit config/network_config.yaml to customize:

```yaml
security:
  policies:
    approved_websites:
      - "your-domain.com"
    blocked_websites:
      - "blocked-site.com"
```

### Device Configuration

Modify device settings in:
- backend/simulation/devices/cisco_asa.py
- backend/simulation/devices/fortinet_fgt.py

## Running Tests

```bash
# Run integration tests
bash test_scenarios.sh

# Manual API testing
curl http://localhost:5000/api/health
curl http://localhost:5000/api/scenarios
```

## Troubleshooting

### Ports Already in Use

```bash
# Find what's using the port
lsof -i :80
lsof -i :5000

# Change ports in docker-compose.yml if needed
```

### Container Won't Start

```bash
# Check logs
docker-compose logs backend

# Rebuild image
docker-compose build --no-cache
```

### API Not Responding

```bash
# Check container status
docker-compose ps

# Restart services
docker-compose restart

# Test health endpoint
curl -v http://localhost:5000/api/health
```

### Docker Volume Issues

```bash
# Remove all Docker data
docker-compose down -v

# Rebuild from scratch
docker-compose build --no-cache
docker-compose up
```

## Performance Tuning

### Backend Optimization
- Enable caching
- Use connection pooling
- Optimize queries

### Frontend Optimization
- Minify JavaScript
- Enable gzip compression
- Cache static assets

## Security Considerations

### Secrets Management
- Use .env files (add to .gitignore)
- Don't commit secrets to git

### Network Security
- Restrict container ports
- Use private networks
- Implement firewall rules

### API Security
- Add authentication if needed
- Implement rate limiting
- Validate all inputs

## Production Deployment

### Requirements
- Reverse proxy (nginx, HAProxy)
- SSL/TLS certificates
- Monitoring and alerting
- Backup strategy
- Log aggregation

---

**Project Version**: 1.0  
**Last Updated**: May 2026  

For issues or questions, see README.md or contact the development team.
