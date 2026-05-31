// API Client for backend communication

const API_BASE_URL = "/api";

class APIClient {
  constructor(baseUrl = API_BASE_URL) {
    this.baseUrl = baseUrl;
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseUrl}${endpoint}`;
    const config = {
      headers: {
        "Content-Type": "application/json",
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error(`API request failed: ${error}`);
      throw error;
    }
  }

  // Device endpoints
  async getDeviceStatus() {
    return this.request("/device-status");
  }

  // Scenario endpoints
  async getAvailableScenarios() {
    return this.request("/scenarios");
  }

  async runScenario(scenarioId) {
    return this.request("/scenario/run", {
      method: "POST",
      body: JSON.stringify({ scenario_id: scenarioId }),
    });
  }

  // Simulation endpoints
  async getAllSimulations() {
    return this.request("/simulations");
  }

  async getSimulation(flowId) {
    return this.request(`/simulation/${flowId}`);
  }

  async simulateCustomTraffic(trafficConfig) {
    return this.request("/traffic/simulate", {
      method: "POST",
      body: JSON.stringify(trafficConfig),
    });
  }

  // Policy endpoints
  async getCiscoPolicies() {
    return this.request("/policies/cisco");
  }

  async getFortinetPolicies() {
    return this.request("/policies/fortinet");
  }

  // Control endpoints
  async reset() {
    return this.request("/reset", {
      method: "POST",
    });
  }

  // Health check
  async healthCheck() {
    return this.request("/health");
  }
}

// Create global API client instance
const apiClient = new APIClient();
