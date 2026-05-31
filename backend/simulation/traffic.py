"""Traffic flow generator for simulations"""
from dataclasses import dataclass
from typing import List, Dict, Any, Optional


@dataclass
class TrafficScenario:
    """Represents a traffic scenario for simulation"""
    source_ip: str
    destination_ip: str
    destination: str
    protocol: str
    port: int
    payload_type: Optional[str] = None


class TrafficGenerator:
    """Generates realistic traffic flows for scenarios"""
    
    APPROVED_WEBSITES = [
        "google.com",
        "github.com",
        "stackoverflow.com",
        "wikipedia.org",
        "amazon.com"
    ]
    
    BLOCKED_WEBSITES = [
        "facebook.com",
        "twitter.com",
        "tiktok.com",
        "instagram.com",
        "youtube.com"
    ]
    
    MALWARE_PAYLOADS = [
        {"type": "exe", "name": "malware.exe"},
        {"type": "dll", "name": "malicious.dll"},
        {"type": "bat", "name": "script.bat"},
    ]
    
    @staticmethod
    def web_traffic(destination: str, is_https: bool = True) -> TrafficScenario:
        """Generate standard web traffic"""
        protocol = "HTTPS" if is_https else "HTTP"
        port = 443 if is_https else 80
        return TrafficScenario(
            source_ip="192.168.1.100",
            destination_ip="8.8.8.8",
            destination=destination,
            protocol=protocol,
            port=port
        )
    
    @staticmethod
    def malware_traffic(payload_type: str = "exe") -> TrafficScenario:
        """Generate malicious traffic"""
        return TrafficScenario(
            source_ip="203.0.113.50",
            destination_ip="192.168.1.50",
            destination="malicious.net",
            protocol="HTTP",
            port=80,
            payload_type=payload_type
        )
    
    @staticmethod
    def social_media_traffic(site: str) -> TrafficScenario:
        """Generate social media traffic"""
        return TrafficScenario(
            source_ip="192.168.1.100",
            destination_ip="31.13.64.1",
            destination=site,
            protocol="HTTPS",
            port=443
        )
