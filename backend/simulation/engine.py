"""
Main simulation engine orchestrating traffic flow through Cisco ASA and Fortinet FortiGate
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime
from simulation.devices.cisco_asa import CiscoASA, TrafficFlow, TrafficProtocol
from simulation.devices.fortinet_fgt import FortinetFortiGate
from policies.security_policies import PolicyEngine, PolicyAction, ACLRule, DEFAULT_CISCO_ACLS, DEFAULT_FORTINET_POLICIES


@dataclass
class SimulationResult:
    """Result of a traffic simulation"""
    flow_id: str
    source_ip: str
    destination: str
    protocol: str
    cisco_decision: str
    fortinet_decision: str
    final_decision: str
    path: List[str]
    timestamp: str
    details: Dict[str, Any]


class SimulationEngine:
    """Main network simulation engine"""
    
    def __init__(self):
        self.cisco_asa = CiscoASA()
        self.fortinet_fgt = FortinetFortiGate()
        self.policy_engine = PolicyEngine()
        self.simulation_results: List[SimulationResult] = []
        self.flow_counter = 0
        
        # Initialize default policies
        self._initialize_default_policies()
    
    def _initialize_default_policies(self) -> None:
        """Set up default ACL and security policies"""
        # Add Cisco ACL rules
        for acl in DEFAULT_CISCO_ACLS:
            self.cisco_asa.add_acl_rule(acl)
        
        # Add Fortinet policies
        for policy in DEFAULT_FORTINET_POLICIES:
            self.fortinet_fgt.add_security_policy(policy)
    
    def add_cisco_acl_rule(self, rule: Dict[str, Any]) -> None:
        """Add a custom Cisco ACL rule"""
        self.cisco_asa.add_acl_rule(rule)
    
    def add_fortinet_security_policy(self, policy: Dict[str, Any]) -> None:
        """Add a custom Fortinet security policy"""
        self.fortinet_fgt.add_security_policy(policy)
    
    def add_blocked_site(self, domain: str) -> None:
        """Add a domain to the blocked sites list"""
        self.fortinet_fgt.add_blocked_site(domain)
    
    def add_threat_signature(self, signature: Dict[str, Any]) -> None:
        """Add a malware threat signature"""
        self.fortinet_fgt.add_threat_signature(signature)
    
    def simulate_traffic(self, source_ip: str, destination_ip: str, 
                        destination: str, protocol: str, port: int,
                        payload_type: Optional[str] = None) -> SimulationResult:
        """
        Simulate traffic flow through network devices
        Path: Source -> Cisco ASA -> Fortinet FortiGate -> Destination
        """
        self.flow_counter += 1
        flow_id = f"flow_{self.flow_counter}"
        
        # Create traffic flow
        traffic_flow = TrafficFlow(
            source_ip=source_ip,
            destination_ip=destination_ip,
            protocol=TrafficProtocol[protocol.upper()],
            port=port,
            destination=destination,
            payload_type=payload_type
        )
        
        # Step 1: Cisco ASA evaluation
        cisco_decision = self.cisco_asa.evaluate_traffic(traffic_flow)
        cisco_result = cisco_decision.decision.value
        
        # Step 2: Fortinet FortiGate inspection (only if Cisco allowed it)
        final_decision = cisco_result
        fortinet_result = None
        fortinet_event = None
        path = ["Source", "Cisco-ASA"]
        
        if cisco_result == "allow" or cisco_result == "inspect":
            # Traffic passes to Fortinet for inspection
            fortinet_event = self.fortinet_fgt.inspect_traffic(
                source_ip=source_ip,
                destination=destination,
                protocol=protocol,
                payload_type=payload_type
            )
            fortinet_result = fortinet_event.decision.value
            path.append("Fortinet-FortiGate")
            
            # Fortinet decision overrides Cisco if it denies
            if fortinet_result == "block":
                final_decision = "blocked"
            else:
                final_decision = "allowed"
        else:
            fortinet_result = "not_evaluated"
            final_decision = "blocked"
        
        path.append("Destination" if final_decision == "allowed" else "Dropped")
        
        # Create simulation result
        result = SimulationResult(
            flow_id=flow_id,
            source_ip=source_ip,
            destination=destination,
            protocol=protocol,
            cisco_decision=cisco_result,
            fortinet_decision=fortinet_result,
            final_decision=final_decision,
            path=path,
            timestamp=datetime.now().isoformat(),
            details={
                "cisco_reason": cisco_decision.reason,
                "fortinet_reason": fortinet_event.reason if fortinet_event else "Not evaluated",
                "threat_level": fortinet_event.threat_level.value if fortinet_event else None,
                "event_type": fortinet_event.event_type if fortinet_event else None
            }
        )
        
        self.simulation_results.append(result)
        return result
    
    def get_simulation_results(self) -> List[Dict[str, Any]]:
        """Get all simulation results"""
        return [asdict(r) for r in self.simulation_results]
    
    def get_device_status(self) -> Dict[str, Any]:
        """Get status of both devices"""
        return {
            "cisco_asa": self.cisco_asa.get_status(),
            "fortinet_fgt": self.fortinet_fgt.get_status(),
            "total_simulations": len(self.simulation_results)
        }
    
    def reset_simulation(self) -> None:
        """Reset simulation state"""
        self.cisco_asa = CiscoASA()
        self.fortinet_fgt = FortinetFortiGate()
        self.simulation_results = []
        self.flow_counter = 0
        self._initialize_default_policies()
