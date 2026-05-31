"""
Policy engine for managing ACLs and security policies
"""
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class PolicyAction(Enum):
    ALLOW = "allow"
    DENY = "deny"
    INSPECT = "inspect"


@dataclass
class ACLRule:
    """Access Control List Rule"""
    rule_id: str
    name: str
    source: str
    destination: str
    protocol: str
    port: Optional[int]
    action: PolicyAction
    reason: str


class PolicyEngine:
    """Policy and ACL management engine"""
    
    def __init__(self):
        self.acl_rules: List[ACLRule] = []
        self.security_policies: List[Dict[str, Any]] = []
    
    def add_acl_rule(self, rule: ACLRule) -> None:
        """Add an ACL rule"""
        self.acl_rules.append(rule)
    
    def add_security_policy(self, policy: Dict[str, Any]) -> None:
        """Add a security policy"""
        self.security_policies.append(policy)
    
    def get_acl_rules(self) -> List[ACLRule]:
        """Get all ACL rules"""
        return self.acl_rules
    
    def get_security_policies(self) -> List[Dict[str, Any]]:
        """Get all security policies"""
        return self.security_policies
    
    def get_policy_count(self) -> Dict[str, int]:
        """Get counts of policies"""
        return {
            "acl_rules": len(self.acl_rules),
            "security_policies": len(self.security_policies)
        }


# Default policies
DEFAULT_CISCO_ACLS = [
    {
        "rule_id": "rule_001",
        "name": "Allow Internal HTTP/HTTPS Outbound",
        "source": "192.168.1.0/24",
        "destination": "any",
        "protocol": "TCP",
        "port": [80, 443],
        "action": "inspect",
        "reason": "Allow corporate web browsing"
    },
    {
        "rule_id": "rule_002",
        "name": "Allow DNS Outbound",
        "source": "192.168.1.0/24",
        "destination": "any",
        "protocol": "UDP",
        "port": 53,
        "action": "allow",
        "reason": "Allow DNS resolution"
    },
    {
        "rule_id": "rule_003",
        "name": "Deny All Inbound",
        "source": "any",
        "destination": "192.168.1.0/24",
        "protocol": "any",
        "port": "any",
        "action": "deny",
        "reason": "Default deny inbound"
    }
]

DEFAULT_FORTINET_POLICIES = [
    {
        "policy_id": "policy_001",
        "name": "Block Malware",
        "action": "block",
        "antivirus": True,
        "threat_level": "critical"
    },
    {
        "policy_id": "policy_002",
        "name": "Block Social Media",
        "action": "block",
        "web_filter": True,
        "categories": ["social-media", "streaming-media"]
    },
    {
        "policy_id": "policy_003",
        "name": "Log All Traffic",
        "action": "inspect",
        "logging": True,
        "reason": "Audit trail"
    }
]
