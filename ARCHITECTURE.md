# Architecture Documentation

## System Overview

Network Traffic Simulation is a Python-based system that simulates enterprise network traffic flowing through Cisco ASA and Fortinet FortiGate security devices.

```
┌─────────────────────────────────────────────────────────────┐
│                    Traffic Source                            │
│         (Internal User / External Attacker)                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────┐
│          Network Traffic Simulation Engine                │
│  ┌────────────────────────────────────────────────────┐  │
│  │         SimulationEngine (Orchestrator)             │  │
│  │  - Manages traffic flows                            │  │
│  │  - Coordinates device decisions                     │  │
│  │  - Tracks statistics                               │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────┬───────────────────────────────────┘
                       │
        ┌──────────────┴──────────────┐
        ▼                             ▼
    ┌────────────┐            ┌──────────────┐
    │ Cisco ASA  │            │ Fortinet FGT │
    │ (Perimeter │            │ (DPI Layer)  │
    │ Firewall)  │            │              │
    │            │            │              │
    │ • ACL      │            │ • Malware    │
    │   Rules    │            │   Detection  │
    │ • Protocol │────────────│ • Content    │
    │   Filters  │            │   Filtering  │
    │ • Stats    │            │ • Policies   │
    └────────────┘            └──────────────┘
        │                             │
        └──────────────┬──────────────┘
                       ▼
              ┌─────────────────┐
              │ Destination     │
              │ (Allow/Block)   │
              └─────────────────┘
```

## Component Architecture

### Backend Components

#### 1. Simulation Engine (`backend/simulation/engine.py`)

**Purpose**: Orchestrates traffic simulation through security devices

**Responsibilities**:
- Create traffic flows
- Route through Cisco ASA first
- Then route through Fortinet FortiGate
- Aggregate statistics
- Manage simulation state

**Key Methods**:
- `simulate_traffic()` - Main simulation orchestrator
- `get_device_status()` - Retrieve device statistics
- `reset_simulation()` - Clear state

#### 2. Device Models

**Cisco ASA (`backend/simulation/devices/cisco_asa.py`)**
- Represents Cisco Adaptive Security Appliance
- Evaluates Access Control Lists (ACLs)
- Makes allow/deny/inspect decisions
- Tracks traffic statistics
- Decision logic: Default allow outbound, deny inbound

**Fortinet FortiGate (`backend/simulation/devices/fortinet_fgt.py`)**
- Represents Fortinet advanced threat protection
- Performs deep packet inspection
- Detects malware via signatures
- Enforces security policies
- Blocks social media sites
- Tracks security events

#### 3. Policy Engine (`backend/policies/security_policies.py`)

**Purpose**: Define and manage security policies

**Components**:
- ACL Rules - Access control list definitions
- Security Policies - Cisco and Fortinet policies
- Threat Signatures - Malware detection patterns
- Policy Evaluation - Rule matching logic

#### 4. Traffic Generator (`backend/simulation/traffic.py`)

**Purpose**: Generate realistic traffic scenarios

**Traffic Types**:
- Web traffic (HTTP/HTTPS)
- Malware payloads
- Social media requests
- DNS queries

#### 5. Scenario Runners

**Permitted Web (`backend/scenarios/permitted_web.py`)**
- Simulate approved website access
- 4 approved destinations
- Expected: All traffic allowed

**Malware Blocked (`backend/scenarios/malware_blocked.py`)**
- Simulate external attacker sending malware
- 3 different payload types
- Expected: All blocked at FortiGate layer

**Social Media (`backend/scenarios/social_media.py`)**
- Simulate employee accessing social media
- 5 blocked platforms
- Expected: All blocked by policy

#### 6. REST API (`backend/api/app.py`)

**Framework**: Flask with CORS support

**Endpoints**:
- Health checks
- Scenario management
- Device status
- Simulation results
- Policy management
- System control

### Frontend Components

#### 1. Dashboard (`frontend/index.html`)

**Layout**:
- Header with branding
- Sidebar with scenario controls
- Main content area with visualization
- Results table
- Event log
- Device status cards

#### 2. Visualization (`frontend/assets/js/visualization.js`)

**Library**: Cytoscape.js

**Features**:
- Network topology rendering
- Path highlighting (green=allowed, red=blocked)
- Real-time traffic animation
- Device nodes and connections

#### 3. API Client (`frontend/assets/js/api-client.js`)

**Purpose**: Communicate with backend

**Methods**:
- REST API calls
- Response handling
- Error management
- JSON serialization

#### 4. Dashboard Logic (`frontend/assets/js/dashboard.js`)

**Purpose**: Dashboard interactivity

**Features**:
- Scenario execution
- Results display
- Event logging
- Device status updates
- Reset functionality

#### 5. Styling (`frontend/assets/css/styles.css`)

**Design**:
- Responsive layout
- Color-coded decisions
- Professional branding
- Cisco (blue) and Fortinet (orange) colors

### Infrastructure Components

#### Docker Configuration

**Backend Container**:
- Base: Python 3.10-slim
- Runs: Flask API server
- Port: 5000
- Volume: Source code for development

**Frontend Container**:
- Base: nginx:alpine
- Serves: HTML/CSS/JS dashboard
- Port: 80
- Proxy: Routes /api to backend

**Network**:
- Custom Docker network
- Internal communication between containers
- Port mapping for external access

---

## Data Flow

### Scenario Execution Flow

```
1. User clicks "Run" button
   │
   ├─→ Frontend sends POST to /api/scenario/run
   │
2. Backend receives request
   │
   ├─→ Creates SimulationEngine instance (or uses existing)
   ├─→ Sets up scenario environment
   │
3. Scenario execution
   │
   ├─→ Generate traffic flows
   ├─→ For each flow:
   │   ├─→ Pass to Cisco ASA
   │   ├─→ Evaluate ACL rules
   │   ├─→ Make allow/deny/inspect decision
   │   │
   │   ├─→ If allowed/inspect → Pass to Fortinet
   │   ├─→ Evaluate threat signatures
   │   ├─→ Check content policies
   │   ├─→ Make allow/block decision
   │   │
   │   ├─→ Create SimulationResult
   │   ├─→ Update device statistics
   │   └─→ Log security events
   │
4. Compile results
   │
   ├─→ Gather all flow results
   ├─→ Aggregate device statistics
   ├─→ Format response
   │
5. Send to frontend
   │
   ├─→ Return JSON with results
   │
6. Frontend displays
   │
   ├─→ Update results table
   ├─→ Highlight network paths
   ├─→ Update device status
   └─→ Add to event log
```

### Decision Logic Flow

```
Traffic Flow Received
    │
    ├─→ [Cisco ASA ACL Check]
    │   ├─→ Match rules
    │   ├─→ Evaluate condition
    │   └─→ Decision: ALLOW/DENY/INSPECT
    │
    ├─→ If DENY → BLOCKED (end)
    │
    ├─→ If ALLOW or INSPECT
    │   │
    │   └─→ [Fortinet FortiGate DPI]
    │       ├─→ [1] Malware Detection
    │       │   ├─→ Match signatures
    │       │   └─→ If match → BLOCK (critical)
    │       │
    │       ├─→ [2] Content Filtering
    │       │   ├─→ Check site category
    │       │   └─→ If blocked site → BLOCK (policy)
    │       │
    │       └─→ [3] Policy Enforcement
    │           ├─→ Match policies
    │           └─→ If violation → BLOCK
    │
    └─→ Final Decision: ALLOWED or BLOCKED
```

---

## Data Models

### TrafficFlow

```python
@dataclass
class TrafficFlow:
    source_ip: str           # 192.168.1.100
    destination_ip: str      # 8.8.8.8
    protocol: TrafficProtocol # HTTP, HTTPS, DNS, etc.
    port: int                # 80, 443, 53, etc.
    destination: str         # google.com, facebook.com
    payload_type: Optional[str]  # exe, dll, malware, etc.
    timestamp: str           # ISO format timestamp
```

### Decision

```python
@dataclass
class Decision:
    decision: TrafficDecision  # ALLOW, DENY, INSPECT
    reason: str               # Human readable reason
    device: str               # Device that made decision
    timestamp: str            # ISO format timestamp
```

### SecurityEvent

```python
@dataclass
class SecurityEvent:
    event_type: str          # TRAFFIC, MALWARE, POLICY_VIOLATION
    threat_level: ThreatLevel # INFO, LOW, MEDIUM, HIGH, CRITICAL
    source_ip: str           # 203.0.113.50
    destination: str         # malicious.net
    reason: str              # Detailed reason
    decision: SecurityDecision # ALLOW, BLOCK, QUARANTINE, ALERT
    timestamp: str           # ISO format timestamp
```

### SimulationResult

```python
@dataclass
class SimulationResult:
    flow_id: str             # flow_1, flow_2, etc.
    source_ip: str
    destination: str
    protocol: str
    cisco_decision: str      # allow, deny, inspect
    fortinet_decision: str   # allow, block, not_evaluated
    final_decision: str      # allowed, blocked
    path: List[str]          # Network path traversed
    timestamp: str
    details: Dict             # Additional info
```

---

## Module Interactions

```
Frontend (HTML/CSS/JS)
    │
    ├─→ api-client.js (API Communication)
    │       │
    │       └─→ REST API Calls
    │           │
    │           └─→ Backend API (Flask)
    │
    ├─→ visualization.js (Cytoscape.js)
    │       │
    │       └─→ Network Topology Display
    │
    └─→ dashboard.js (Main Logic)
            │
            └─→ Updates UI with backend results


Backend (Python)
    │
    ├─→ app.py (Flask API)
    │       │
    │       ├─→ Receive HTTP requests
    │       ├─→ Route to handlers
    │       └─→ Return JSON responses
    │
    ├─→ engine.py (SimulationEngine)
    │       │
    │       ├─→ Orchestrate simulation
    │       ├─→ Manage devices
    │       └─→ Track results
    │
    ├─→ Cisco ASA (cisco_asa.py)
    │       │
    │       ├─→ Evaluate ACL rules
    │       ├─→ Make initial decision
    │       └─→ Update statistics
    │
    ├─→ Fortinet FortiGate (fortinet_fgt.py)
    │       │
    │       ├─→ Detect malware
    │       ├─→ Enforce policies
    │       └─→ Log security events
    │
    └─→ Scenario Runners
            │
            ├─→ permitted_web.py
            ├─→ malware_blocked.py
            └─→ social_media.py
```

---

## State Management

### SimulationEngine State

```
SimulationEngine
├── cisco_asa
│   ├── acl_rules[]
│   ├── decision_log[]
│   └── traffic_stats{}
│
├── fortinet_fgt
│   ├── security_policies[]
│   ├── threat_signatures[]
│   ├── blocked_sites[]
│   ├── security_log[]
│   └── threat_stats{}
│
├── policy_engine
│   ├── acl_rules[]
│   └── security_policies[]
│
└── simulation_results[]
```

### Scenario Execution State

```
Before Scenario:
- Clear results
- Reset statistics
- Load policies

During Scenario:
- Generate traffic
- Route through devices
- Collect decisions
- Update stats

After Scenario:
- Aggregate results
- Format response
- Ready for next scenario
```

---

## Security Flow

### Permitted Web Traffic Flow

```
Traffic: 192.168.1.100 → google.com:443 (HTTPS)
    │
    └─→ Cisco ASA
        ├─→ Source: 192.168.1.0/24 ✓
        ├─→ Destination: any ✓
        ├─→ Protocol: TCP ✓
        ├─→ Port: 443 ✓
        └─→ Decision: ALLOW → Pass to Fortinet
            │
            └─→ Fortinet FortiGate
                ├─→ Malware check: No signatures match ✓
                ├─→ Site filter: google.com not blocked ✓
                ├─→ Policy check: No violations ✓
                └─→ Decision: ALLOW → Traffic reaches destination ✓
```

### Malware Block Flow

```
Traffic: 203.0.113.50 → 192.168.1.50:80 (malware.exe)
    │
    └─→ Cisco ASA
        ├─→ Source: 203.0.113.50 (external) ✓
        ├─→ Action: Allow for inspection
        └─→ Decision: ALLOW → Pass to Fortinet
            │
            └─→ Fortinet FortiGate
                ├─→ Malware check: "exe" matches signature ✗
                ├─→ Threat level: CRITICAL ✗
                └─→ Decision: BLOCK → Traffic dropped ✗
                    │
                    └─→ Event: MALWARE detected, blocked at edge
```

### Social Media Block Flow

```
Traffic: 192.168.1.100 → facebook.com:443 (HTTPS)
    │
    └─→ Cisco ASA
        ├─→ Source: 192.168.1.0/24 ✓
        ├─→ Protocol/Port: HTTPS ✓
        └─→ Decision: ALLOW → Pass to Fortinet
            │
            └─→ Fortinet FortiGate
                ├─→ Malware check: No match ✓
                ├─→ Site filter: "facebook.com" blocked ✗
                └─→ Decision: BLOCK → Traffic dropped ✗
                    │
                    └─→ Event: POLICY_VIOLATION, social media site
```

---

## Performance Considerations

### Throughput
- Sequential traffic processing
- Typical: 1000+ flows/minute
- Scaling: Limited by device complexity

### Latency
- Per-flow decision: < 10ms
- Full scenario: < 1 second
- API response: < 200ms

### Memory
- Per device: ~10MB
- Per simulation: ~1MB
- Total baseline: ~50MB

---

## Extensibility

### Adding New Scenarios

1. Create new file: `backend/scenarios/new_scenario.py`
2. Implement: `run_new_scenario(engine)` function
3. Add to API: `backend/api/app.py` route
4. Add UI button: `frontend/index.html`

### Adding New Policies

1. Define rules in `backend/policies/security_policies.py`
2. Implement matching logic in device models
3. Update scenario runners to use new policies

### Adding New Device Models

1. Create class extending device interface
2. Implement required methods (evaluate_traffic, get_status)
3. Integrate into SimulationEngine
4. Update API to expose new device

---

**Version**: 1.0  
**Last Updated**: May 2026  

For questions or modifications, refer to source code documentation.
