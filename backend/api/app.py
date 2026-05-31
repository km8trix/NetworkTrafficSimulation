"""
Flask REST API for Network Traffic Simulation
"""
import os
import sys
from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from simulation.engine import SimulationEngine
from scenarios.permitted_web import run_permitted_web_scenario, setup_web_traffic_environment
from scenarios.malware_blocked import run_malware_scenario, setup_malware_environment
from scenarios.social_media import run_social_media_scenario, setup_social_media_environment


app = Flask(__name__)
CORS(app)

# Global simulation engine
simulation_engine = SimulationEngine()


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Network Traffic Simulation API"
    })


@app.route('/api/device-status', methods=['GET'])
def get_device_status():
    """Get status of all network devices"""
    return jsonify(simulation_engine.get_device_status())


@app.route('/api/scenarios', methods=['GET'])
def get_available_scenarios():
    """List available scenarios"""
    return jsonify({
        "scenarios": [
            {
                "id": "permitted_web",
                "name": "Permitted Web Traffic",
                "description": "Demonstrates normal corporate web browsing"
            },
            {
                "id": "malware_blocked",
                "name": "Malware Blocked at Edge",
                "description": "Shows FortiGate detecting and blocking malware"
            },
            {
                "id": "social_media",
                "name": "Social Media Restricted",
                "description": "Demonstrates policy-based blocking of social media"
            }
        ]
    })


@app.route('/api/scenario/run', methods=['POST'])
def run_scenario():
    """Run a specific scenario"""
    data = request.get_json()
    scenario_id = data.get('scenario_id')
    
    try:
        if scenario_id == 'permitted_web':
            setup_web_traffic_environment(simulation_engine)
            result = run_permitted_web_scenario(simulation_engine)
        elif scenario_id == 'malware_blocked':
            simulation_engine.reset_simulation()
            setup_malware_environment(simulation_engine)
            result = run_malware_scenario(simulation_engine)
        elif scenario_id == 'social_media':
            simulation_engine.reset_simulation()
            setup_social_media_environment(simulation_engine)
            result = run_social_media_scenario(simulation_engine)
        else:
            return jsonify({"error": "Unknown scenario"}), 400
        
        return jsonify({
            "success": True,
            "result": result,
            "device_status": simulation_engine.get_device_status()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/simulations', methods=['GET'])
def get_all_simulations():
    """Get all simulation results"""
    return jsonify({
        "simulations": simulation_engine.get_simulation_results(),
        "total": len(simulation_engine.simulation_results)
    })


@app.route('/api/simulation/<flow_id>', methods=['GET'])
def get_simulation(flow_id):
    """Get a specific simulation result"""
    for result in simulation_engine.simulation_results:
        if result.flow_id == flow_id:
            from dataclasses import asdict
            return jsonify(asdict(result))
    return jsonify({"error": "Simulation not found"}), 404


@app.route('/api/reset', methods=['POST'])
def reset_simulation():
    """Reset simulation state"""
    global simulation_engine
    simulation_engine.reset_simulation()
    return jsonify({
        "success": True,
        "message": "Simulation reset",
        "device_status": simulation_engine.get_device_status()
    })


@app.route('/api/traffic/simulate', methods=['POST'])
def simulate_custom_traffic():
    """Simulate custom traffic flow"""
    data = request.get_json()
    
    try:
        result = simulation_engine.simulate_traffic(
            source_ip=data.get('source_ip'),
            destination_ip=data.get('destination_ip'),
            destination=data.get('destination'),
            protocol=data.get('protocol', 'HTTP'),
            port=data.get('port', 80),
            payload_type=data.get('payload_type')
        )
        
        from dataclasses import asdict
        return jsonify({
            "success": True,
            "result": asdict(result)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/policies/cisco', methods=['GET'])
def get_cisco_policies():
    """Get Cisco ASA ACL rules"""
    return jsonify({
        "device": "Cisco ASA",
        "rules": simulation_engine.cisco_asa.acl_rules
    })


@app.route('/api/policies/fortinet', methods=['GET'])
def get_fortinet_policies():
    """Get Fortinet security policies"""
    return jsonify({
        "device": "Fortinet FortiGate",
        "policies": simulation_engine.fortinet_fgt.security_policies,
        "blocked_sites": simulation_engine.fortinet_fgt.blocked_sites
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
