"""
Fortinet FortiGate device model
Represents a Fortinet FortiGate advanced threat protection firewall
"""
from enum import Enum
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import re


class ThreatLevel(Enum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SecurityDecision(Enum):
    ALLOW = "allow"
    BLOCK = "block"
    QUARANTINE = "quarantine"
    ALERT = "alert"


@dataclass
class SecurityEvent:
    """Represents a security event detected by FortiGate"""
    event_type: str
    threat_level: ThreatLevel
    source_ip: str
    destination: str
    reason: str
    decision: SecurityDecision
    timestamp: Optional[str] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


class FortinetFortiGate:
    """Fortinet FortiGate Advanced Threat Protection Model"""
    
    def __init__(self, name: str = "Fortinet-FortiGate-3100D"):
        self.name = name
        self.status = "online"
        self.security_policies: List[Dict[str, Any]] = []
        self.threat_signatures: List[Dict[str, Any]] = []
        self.security_log: List[SecurityEvent] = []
        self.blocked_sites: List[str] = []
        self.threat_stats = {
            "blocked": 0,
            "quarantined": 0,
            "alerted": 0,
            "allowed": 0
        }
    
    def add_security_policy(self, policy: Dict[str, Any]) -> None:
        """Add a security policy"""
        self.security_policies.append(policy)
    
    def add_threat_signature(self, signature: Dict[str, Any]) -> None:
        """Add a malware/threat signature"""
        self.threat_signatures.append(signature)
    
    def add_blocked_site(self, domain: str) -> None:
        """Add a domain to the blocked sites list"""
        self.blocked_sites.append(domain)
    
    def inspect_traffic(self, source_ip: str, destination: str, 
                       protocol: str, payload_type: Optional[str] = None) -> SecurityEvent:
        """
        Inspect traffic for threats and policy violations
        """
        decision = SecurityDecision.ALLOW
        threat_level = ThreatLevel.INFO
        reason = "Clean traffic"
        event_type = "TRAFFIC"
        
        # Check for social media/blocked sites
        if self._is_blocked_site(destination):
            decision = SecurityDecision.BLOCK
            threat_level = ThreatLevel.MEDIUM
            reason = "Policy violation: Blocked site"
            event_type = "POLICY_VIOLATION"
        
        # Check for malware signatures
        elif payload_type and self._matches_threat_signature(payload_type):
            decision = SecurityDecision.BLOCK
            threat_level = ThreatLevel.CRITICAL
            reason = "Malware detected"
            event_type = "MALWARE"
        
        # Check security policies
        elif self._violates_policy(source_ip, destination, protocol):
            decision = SecurityDecision.BLOCK
            threat_level = ThreatLevel.HIGH
            reason = "Security policy violation"
            event_type = "POLICY_VIOLATION"
        
        # Create security event
        event = SecurityEvent(
            event_type=event_type,
            threat_level=threat_level,
            source_ip=source_ip,
            destination=destination,
            reason=reason,
            decision=decision
        )
        
        # Update stats
        if decision == SecurityDecision.ALLOW:
            self.threat_stats["allowed"] += 1
        elif decision == SecurityDecision.BLOCK:
            self.threat_stats["blocked"] += 1
        elif decision == SecurityDecision.QUARANTINE:
            self.threat_stats["quarantined"] += 1
        elif decision == SecurityDecision.ALERT:
            self.threat_stats["alerted"] += 1
        
        self.security_log.append(event)
        return event
    
    def _is_blocked_site(self, destination: str) -> bool:
        """Check if destination is in blocked sites list"""
        for site in self.blocked_sites:
            if site.lower() in destination.lower():
                return True
        return False
    
    def _matches_threat_signature(self, payload_type: str) -> bool:
        """Check if payload matches any threat signature"""
        for signature in self.threat_signatures:
            pattern = signature.get("pattern", "")
            if pattern and re.search(pattern, payload_type, re.IGNORECASE):
                return True
        return False
    
    def _violates_policy(self, source_ip: str, destination: str, protocol: str) -> bool:
        """Check if traffic violates any security policy"""
        for policy in self.security_policies:
            # Check if policy applies
            source_match = policy.get("source") == source_ip or policy.get("source") == "any"
            dest_match = policy.get("destination") == destination or policy.get("destination") == "any"
            proto_match = policy.get("protocol") == protocol or policy.get("protocol") == "any"
            
            if source_match and dest_match and proto_match:
                if policy.get("action") == "block":
                    return True
        
        return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get device status and statistics"""
        return {
            "name": self.name,
            "status": self.status,
            "threat_stats": self.threat_stats,
            "security_policies_count": len(self.security_policies),
            "threat_signatures_count": len(self.threat_signatures),
            "blocked_sites_count": len(self.blocked_sites),
            "security_events_logged": len(self.security_log)
        }
