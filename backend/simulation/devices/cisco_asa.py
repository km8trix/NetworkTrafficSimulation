"""
Cisco ASA device model
Represents a Cisco Adaptive Security Appliance perimeter firewall
"""
from enum import Enum
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime


class TrafficDecision(Enum):
    ALLOW = "allow"
    DENY = "deny"
    INSPECT = "inspect"


class TrafficProtocol(Enum):
    HTTP = "HTTP"
    HTTPS = "HTTPS"
    DNS = "DNS"
    FTP = "FTP"
    SSH = "SSH"
    TELNET = "TELNET"


@dataclass
class TrafficFlow:
    """Represents a network traffic flow"""
    source_ip: str
    destination_ip: str
    protocol: TrafficProtocol
    port: int
    destination: str
    payload_type: Optional[str] = None
    timestamp: Optional[str] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


@dataclass
class Decision:
    """Result of traffic decision"""
    decision: TrafficDecision
    reason: str
    device: str
    timestamp: Optional[str] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


class CiscoASA:
    """Cisco ASA Firewall Model"""
    
    def __init__(self, name: str = "Cisco-ASA-5515"):
        self.name = name
        self.status = "online"
        self.acl_rules: List[Dict[str, Any]] = []
        self.decision_log: List[Decision] = []
        self.traffic_stats = {
            "allowed": 0,
            "denied": 0,
            "inspected": 0
        }
    
    def add_acl_rule(self, rule: Dict[str, Any]) -> None:
        """Add an access control list rule"""
        self.acl_rules.append(rule)
    
    def evaluate_traffic(self, flow: TrafficFlow) -> Decision:
        """
        Evaluate incoming traffic against ACL rules
        Default policy: allow outbound, deny inbound
        """
        decision = TrafficDecision.ALLOW
        reason = "Default allow outbound"
        
        # Check if traffic matches any ACL rules
        for rule in self.acl_rules:
            if self._matches_rule(flow, rule):
                if rule.get("action") == "deny":
                    decision = TrafficDecision.DENY
                    reason = rule.get("reason", "ACL rule deny")
                    break
                elif rule.get("action") == "inspect":
                    decision = TrafficDecision.INSPECT
                    reason = rule.get("reason", "ACL rule inspect")
        
        # Create decision record
        result = Decision(
            decision=decision,
            reason=reason,
            device=self.name
        )
        
        # Update stats
        if decision == TrafficDecision.ALLOW:
            self.traffic_stats["allowed"] += 1
        elif decision == TrafficDecision.DENY:
            self.traffic_stats["denied"] += 1
        elif decision == TrafficDecision.INSPECT:
            self.traffic_stats["inspected"] += 1
        
        self.decision_log.append(result)
        return result
    
    def _matches_rule(self, flow: TrafficFlow, rule: Dict[str, Any]) -> bool:
        """Check if traffic matches a rule"""
        # Match source IP
        if "source" in rule and rule["source"] != flow.source_ip and rule["source"] != "any":
            return False
        
        # Match destination
        if "destination" in rule and rule["destination"] != flow.destination and rule["destination"] != "any":
            return False
        
        # Match protocol
        if "protocol" in rule and rule["protocol"] != flow.protocol.value and rule["protocol"] != "any":
            return False
        
        # Match port
        if "port" in rule and rule["port"] != flow.port and rule["port"] != "any":
            return False
        
        return True
    
    def get_status(self) -> Dict[str, Any]:
        """Get device status and statistics"""
        return {
            "name": self.name,
            "status": self.status,
            "traffic_stats": self.traffic_stats,
            "acl_rules_count": len(self.acl_rules),
            "decisions_logged": len(self.decision_log)
        }
