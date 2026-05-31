"""
Integration tests for Network Traffic Simulation
Tests all scenarios and verifies expected behavior
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.simulation.engine import SimulationEngine
from backend.scenarios.permitted_web import run_permitted_web_scenario
from backend.scenarios.malware_blocked import run_malware_scenario
from backend.scenarios.social_media import run_social_media_scenario


class TestResults:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
    
    def add_pass(self, test_name, message=""):
        self.passed += 1
        self.tests.append({"name": test_name, "status": "PASS", "message": message})
        print(f"✓ {test_name}")
        if message:
            print(f"  {message}")
    
    def add_fail(self, test_name, message=""):
        self.failed += 1
        self.tests.append({"name": test_name, "status": "FAIL", "message": message})
        print(f"✗ {test_name}")
        if message:
            print(f"  {message}")
    
    def summary(self):
        total = self.passed + self.failed
        print(f"\n{'='*60}")
        print(f"Integration Test Results")
        print(f"{'='*60}")
        print(f"Total Tests: {total}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print(f"Success Rate: {(self.passed/total*100):.1f}%" if total > 0 else "N/A")
        return self.failed == 0


def test_permitted_web_scenario():
    """Test 1: Permitted Web Traffic Scenario"""
    results = TestResults()
    
    print("\n" + "="*60)
    print("TEST 1: Permitted Web Traffic Scenario")
    print("="*60)
    
    try:
        engine = SimulationEngine()
        result = run_permitted_web_scenario(engine)
        
        # Verify scenario executed
        if result and "flows" in result:
            results.add_pass("Scenario executed successfully")
        else:
            results.add_fail("Scenario failed to execute")
            return results
        
        # Verify flows created
        flows = result.get("flows", [])
        if len(flows) == 4:
            results.add_pass(f"Correct number of flows: {len(flows)}")
        else:
            results.add_fail(f"Expected 4 flows, got {len(flows)}")
        
        # Verify all traffic allowed
        blocked_count = sum(1 for f in flows if f.get("decision") == "blocked")
        if blocked_count == 0:
            results.add_pass("All traffic allowed (0 blocked)")
        else:
            results.add_fail(f"Expected 0 blocked flows, got {blocked_count}")
        
        # Verify destinations
        destinations = [f.get("destination") for f in flows]
        expected_sites = ["google.com", "github.com", "stackoverflow.com", "wikipedia.org"]
        if all(site in destinations for site in expected_sites):
            results.add_pass("All approved websites accessed")
        else:
            results.add_fail(f"Not all expected sites found. Got: {destinations}")
        
    except Exception as e:
        results.add_fail("Exception raised", str(e))
    
    return results


def test_malware_blocked_scenario():
    """Test 2: Malware Blocked at Edge Scenario"""
    results = TestResults()
    
    print("\n" + "="*60)
    print("TEST 2: Malware Blocked at Edge Scenario")
    print("="*60)
    
    try:
        engine = SimulationEngine()
        result = run_malware_scenario(engine)
        
        # Verify scenario executed
        if result and "flows" in result:
            results.add_pass("Scenario executed successfully")
        else:
            results.add_fail("Scenario failed to execute")
            return results
        
        # Verify flows created
        flows = result.get("flows", [])
        if len(flows) == 3:
            results.add_pass(f"Correct number of malware flows: {len(flows)}")
        else:
            results.add_fail(f"Expected 3 flows, got {len(flows)}")
        
        # Verify all malware blocked
        allowed_count = sum(1 for f in flows if f.get("decision") != "blocked")
        if allowed_count == 0:
            results.add_pass("All malware blocked (0 allowed)")
        else:
            results.add_fail(f"Expected all blocked, {allowed_count} allowed through")
        
    except Exception as e:
        results.add_fail("Exception raised", str(e))
    
    return results


def test_social_media_scenario():
    """Test 3: Social Media Restricted Scenario"""
    results = TestResults()
    
    print("\n" + "="*60)
    print("TEST 3: Social Media Restricted by Policy")
    print("="*60)
    
    try:
        engine = SimulationEngine()
        result = run_social_media_scenario(engine)
        
        # Verify scenario executed
        if result and "flows" in result:
            results.add_pass("Scenario executed successfully")
        else:
            results.add_fail("Scenario failed to execute")
            return results
        
        # Verify flows created
        flows = result.get("flows", [])
        if len(flows) == 5:
            results.add_pass(f"Correct number of social media flows: {len(flows)}")
        else:
            results.add_fail(f"Expected 5 flows, got {len(flows)}")
        
        # Verify all social media blocked
        allowed_count = sum(1 for f in flows if f.get("decision") != "blocked")
        if allowed_count == 0:
            results.add_pass("All social media blocked (0 allowed)")
        else:
            results.add_fail(f"Expected all blocked, {allowed_count} allowed through")
        
    except Exception as e:
        results.add_fail("Exception raised", str(e))
    
    return results


def run_all_tests():
    """Run all integration tests"""
    print("\n" + "="*60)
    print("NETWORK TRAFFIC SIMULATION - INTEGRATION TESTS")
    print("="*60)
    
    results = TestResults()
    
    # Run all test suites
    r1 = test_permitted_web_scenario()
    results.passed += r1.passed
    results.failed += r1.failed
    
    r2 = test_malware_blocked_scenario()
    results.passed += r2.passed
    results.failed += r2.failed
    
    r3 = test_social_media_scenario()
    results.passed += r3.passed
    results.failed += r3.failed
    
    # Summary
    print("\n" + "="*60)
    print("OVERALL RESULTS")
    print("="*60)
    print(f"Total Tests: {results.passed + results.failed}")
    print(f"Passed: {results.passed}")
    print(f"Failed: {results.failed}")
    total = results.passed + results.failed
    print(f"Success Rate: {(results.passed/total*100):.1f}%" if total > 0 else "N/A")
    print("="*60)
    
    return results.failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
