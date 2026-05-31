"""
Scenario 1: Permitted Web Traffic
Demonstrates normal corporate web browsing through the security infrastructure
"""
from simulation.engine import SimulationEngine
from simulation.traffic import TrafficGenerator


def run_permitted_web_scenario(engine: SimulationEngine) -> dict:
    """
    Simulate approved web traffic flowing through the network
    User browses to approved websites and traffic is allowed through
    """
    results = {
        "scenario": "Permitted Web Traffic",
        "description": "User browsing approved corporate websites",
        "flows": []
    }
    
    # Test traffic to approved websites
    approved_sites = [
        "google.com",
        "github.com",
        "stackoverflow.com",
        "wikipedia.org"
    ]
    
    for site in approved_sites:
        traffic = TrafficGenerator.web_traffic(site, is_https=True)
        result = engine.simulate_traffic(
            source_ip=traffic.source_ip,
            destination_ip=traffic.destination_ip,
            destination=traffic.destination,
            protocol=traffic.protocol,
            port=traffic.port,
            payload_type=traffic.payload_type
        )
        results["flows"].append({
            "destination": site,
            "decision": result.final_decision,
            "path": result.path,
            "cisco_decision": result.cisco_decision,
            "fortinet_decision": result.fortinet_decision,
            "timestamp": result.timestamp
        })
    
    return results


def setup_web_traffic_environment(engine: SimulationEngine) -> None:
    """Setup network environment for web traffic scenario"""
    # Ensure approved sites are in the whitelist (no blocking)
    # Default allows HTTP/HTTPS traffic from internal network
    pass
