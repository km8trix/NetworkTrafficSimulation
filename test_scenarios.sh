#!/bin/bash

echo "=========================================="
echo "Network Traffic Simulation - Test Suite"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

PASSED=0
FAILED=0

# Test helper
test_scenario() {
  local scenario=$1
  local expected_keyword=$2
  local test_name=$3
  
  echo -n "Testing $test_name... "
  
  response=$(curl -s -X POST http://localhost:5001/api/scenario/run \
    -H "Content-Type: application/json" \
    -d "{\"scenario_id\": \"$scenario\"}")
  
  if echo "$response" | grep -q "$expected_keyword"; then
    echo -e "${GREEN}✓ PASS${NC}"
    ((PASSED++))
  else
    echo -e "${RED}✗ FAIL${NC}"
    echo "  Response: $(echo "$response" | head -c 100)..."
    ((FAILED++))
  fi
}

# Test 1: Health Check
echo "Test 1: API Health Check"
echo -n "  Checking API health... "
health=$(curl -s http://localhost:5001/api/health)
if echo "$health" | grep -q "healthy"; then
  echo -e "${GREEN}✓ PASS${NC}"
  ((PASSED++))
else
  echo -e "${RED}✗ FAIL${NC}"
  ((FAILED++))
fi
echo ""

# Test 2: Scenarios Available
echo "Test 2: Scenarios Endpoint"
echo -n "  Checking available scenarios... "
scenarios=$(curl -s http://localhost:5001/api/scenarios)
if echo "$scenarios" | grep -q "permitted_web" && echo "$scenarios" | grep -q "social_media"; then
  echo -e "${GREEN}✓ PASS${NC}"
  ((PASSED++))
else
  echo -e "${RED}✗ FAIL${NC}"
  ((FAILED++))
fi
echo ""

# Test 3-5: Scenarios
echo "Test 3: Permitted Web Traffic Scenario"
test_scenario "permitted_web" "google.com" "Permitted Web"
echo ""

echo "Test 4: Malware Blocked Scenario"  
test_scenario "malware_blocked" "MALWARE" "Malware Detection"
echo ""

echo "Test 5: Social Media Restriction Scenario"
test_scenario "social_media" "facebook.com" "Social Media Blocking"
echo ""

# Test 6: Device Status
echo "Test 6: Device Status Endpoint"
echo -n "  Checking device status... "
status=$(curl -s http://localhost:5001/api/device-status)
if echo "$status" | grep -q "online"; then
  echo -e "${GREEN}✓ PASS${NC}"
  ((PASSED++))
else
  echo -e "${RED}✗ FAIL${NC}"
  ((FAILED++))
fi
echo ""

# Summary
echo "=========================================="
echo "Test Summary"
echo "=========================================="
TOTAL=$((PASSED + FAILED))
echo "Total: $TOTAL"
echo -e "Passed: ${GREEN}$PASSED${NC}"
echo -e "Failed: ${RED}$FAILED${NC}"

if [ $FAILED -eq 0 ]; then
  echo -e "${GREEN}All tests passed!${NC}"
  exit 0
else
  echo -e "${RED}Some tests failed${NC}"
  exit 1
fi
