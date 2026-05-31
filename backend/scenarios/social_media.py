"""
Scenario 3: Social Media Restricted by Company Policy
Demonstrates policy-based blocking of social media platforms
"""
from simulation.engine import SimulationEngine
from simulation.traffic import TrafficGenerator


def run_social_media_scenario(engine: SimulationEngine) -> dict:
    """
    Simulate social media traffic being blocked by company policy
    Employees attempt to access social media, FortiGate blocks based on policy
    """
    results = {
        "scenario": "Social Media Restricted",
        "description": "Company policy blocking social media platforms",
        "flows": []
    }
    
    # Blocked social media sites
    blocked_sites = [
        "facebook.com",
        "twitter.com",
        "tiktok.com",
        "instagram.com",
        "youtube.com"
    ]
    
    # Add blocked sites to FortiGate
    for site in blocked_sites:
        engine.add_blocked_site(site)
    
    # Add security policy for social media
    engine.add_fortinet_security_policy({
        "policy_id": "social_media_block",
        "name": "Block Social Media",
        "action": "block",
        "web_filter": True,
        "categories": ["social-media"],
        "reason": "Company policy"
    })
    
    # Simulate employee attempts to access social media
    for site in blocked_sites:
        traffic = TrafficGenerator.social_media_traffic(site)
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
            "source": traffic.source_ip,
            "decision": result.final_decision,
            "path": result.path,
            "cisco_decision": result.cisco_decision,
            "fortinet_decision": result.fortinet_decision,
            "reason": result.details.get("fortinet_reason"),
            "timestamp": result.timestamp
        })
    
    return results


def setup_social_media_environment(engine: SimulationEngine) -> None:
    """Setup company policies to block social media"""
    # Social media domains to block
    social_media_sites = [
        "facebook.com",
        "twitter.com",
        "tiktok.com",
        "instagram.com",
        "youtube.com"
    ]
    
    for site in social_media_sites:
        engine.add_blocked_site(site)
    
    # Add FortiGate policy
    engine.add_fortinet_security_policy({
        "policy_id": "block_social",
        "name": "Block Social Media",
        "action": "block",
        "categories": ["social-media"]
    })
