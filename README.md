# Network Traffic Simulation: Cisco & Fortinet Integration

A comprehensive network simulation demonstrating how Cisco ASA and Fortinet FortiGate security devices work together in an enterprise environment. This project showcases three real-world security scenarios with interactive visualization.

## 🎯 Features

### Three Real-World Scenarios
1. **Permitted Web Traffic** - Demonstrates normal corporate web browsing through the security infrastructure
2. **Malware Blocked at the Edge** - Shows Fortinet FortiGate detecting and blocking malicious traffic
3. **Social Media Restricted** - Illustrates policy-based blocking of social media platforms

### Architecture
- **Realistic Device Models** - Simulates actual Cisco ASA and Fortinet FortiGate behavior
- **Traffic Flow Analysis** - Traces traffic through multiple security devices
- **Interactive Dashboard** - Real-time visualization of network topology and traffic decisions
- **Event Logging** - Comprehensive security event tracking

### Technology Stack
- **Backend**: Python 3.10+, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Cytoscape.js
- **Containerization**: Docker & Docker Compose
- **Real-time**: WebSocket support for live updates

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Git

### Installation & Running

```bash
# Clone the repository
git clone <repository-url>
cd NetworkTrafficSimulation

# Build and run with Docker Compose
docker-compose up --build

# Application will be available at http://localhost
# Backend API: http://localhost:5000/api
```

### Local Development (without Docker)

```bash
# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python api/app.py

# Frontend (in another terminal)
# Open frontend/index.html in your browser
```

## 📁 Project Structure

```
NetworkTrafficSimulation/
├── backend/
│   ├── simulation/
│   │   ├── engine.py           # Main simulation orchestrator
│   │   ├── devices/
│   │   │   ├── cisco_asa.py    # Cisco ASA device model
│   │   │   └── fortinet_fgt.py # Fortinet FortiGate model
│   │   └── traffic.py          # Traffic generation utilities
│   ├── policies/
│   │   └── security_policies.py # ACL and policy engine
│   ├── api/
│   │   └── app.py              # Flask REST API
│   ├── scenarios/
│   │   ├── permitted_web.py
│   │   ├── malware_blocked.py
│   │   └── social_media.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── assets/
│   ├── Dockerfile
│   └── nginx.conf
├── config/
│   └── network_config.yaml
├── docker-compose.yml
└── README.md
```

## 🔌 API Endpoints

- `GET /api/health` - Health check
- `GET /api/device-status` - Device statistics
- `GET /api/scenarios` - Available scenarios
- `POST /api/scenario/run` - Execute scenario
- `GET /api/simulations` - All results
- `POST /api/reset` - Reset simulation

## 📊 Traffic Flow

```
Source → Cisco ASA (ACL) → Fortinet FortiGate (DPI) → Destination
```

## 🐳 Docker Commands

```bash
# Build and start
docker-compose up --build

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## 🧪 Usage

1. Open http://localhost in browser
2. Select a scenario (Web Traffic, Malware, Social Media)
3. Click "Run" to simulate traffic
4. View results in dashboard

## 📝 Extending

Add new scenarios by creating files in `backend/scenarios/` following the existing pattern.

