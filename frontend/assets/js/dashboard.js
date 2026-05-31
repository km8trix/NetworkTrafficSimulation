// Main Dashboard Logic

class Dashboard {
  constructor() {
    this.currentResults = [];
    this.setupEventListeners();
    this.init();
  }

  async init() {
    try {
      await this.updateDeviceStatus();
      this.setupScenarioButtons();
    } catch (error) {
      console.error("Failed to initialize dashboard:", error);
    }
  }

  setupEventListeners() {
    // Scenario buttons
    document.querySelectorAll(".run-btn").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        const scenarioItem = e.target.closest(".scenario-item");
        const scenarioId = scenarioItem.dataset.scenario;
        this.runScenario(scenarioId);
      });
    });

    // Reset button
    document.getElementById("reset-btn").addEventListener("click", () => {
      this.resetSimulation();
    });
  }

  setupScenarioButtons() {
    // Additional setup if needed
  }

  async runScenario(scenarioId) {
    try {
      const btn = document.querySelector(
        `[data-scenario="${scenarioId}"] .run-btn`,
      );
      btn.disabled = true;
      btn.textContent = "Running...";

      const result = await apiClient.runScenario(scenarioId);

      this.currentResults = result.result.flows || [];
      this.updateDeviceStatus();
      this.displayResults(result.result);
      this.updateEventLog(result.result);

      btn.disabled = false;
      btn.textContent = "Run";
    } catch (error) {
      console.error("Failed to run scenario:", error);
      alert("Error running scenario: " + error.message);
    }
  }

  async updateDeviceStatus() {
    try {
      const status = await apiClient.getDeviceStatus();

      // Update Cisco ASA status
      document.getElementById("cisco-allowed").textContent =
        status.cisco_asa.traffic_stats.allowed || 0;
      document.getElementById("cisco-denied").textContent =
        status.cisco_asa.traffic_stats.denied || 0;

      // Update Fortinet status
      document.getElementById("fortinet-blocked").textContent =
        status.fortinet_fgt.threat_stats.blocked || 0;
      document.getElementById("fortinet-allowed").textContent =
        status.fortinet_fgt.threat_stats.allowed || 0;
    } catch (error) {
      console.error("Failed to update device status:", error);
    }
  }

  displayResults(scenarioResult) {
    const tbody = document.querySelector("#results-table tbody");
    tbody.innerHTML = "";

    const flows = scenarioResult.flows || [];
    flows.forEach((flow, index) => {
      const row = document.createElement("tr");

      // Determine final decision class
      const finalDecision = flow.decision || flow.final_decision || "unknown";
      const decisionClass =
        finalDecision === "allowed"
          ? "allowed"
          : finalDecision === "blocked"
            ? "blocked"
            : finalDecision === "allow"
              ? "allow"
              : "deny";

      row.innerHTML = `
                <td>${flow.flow_id || `flow_${index + 1}`}</td>
                <td>${flow.source || "N/A"}</td>
                <td>${flow.destination || "N/A"}</td>
                <td>${flow.protocol || "N/A"}</td>
                <td>
                    <span class="decision ${flow.cisco_decision || "unknown"}">
                        ${flow.cisco_decision || "N/A"}
                    </span>
                </td>
                <td>
                    <span class="decision ${flow.fortinet_decision || "unknown"}">
                        ${flow.fortinet_decision || "N/A"}
                    </span>
                </td>
                <td>
                    <span class="decision ${decisionClass}">
                        ${finalDecision}
                    </span>
                </td>
                <td>
                    <small>${flow.reason || flow.details?.cisco_reason || "No details"}</small>
                </td>
            `;
      tbody.appendChild(row);

      // Animate traffic path in visualization
      setTimeout(() => {
        if (flow.path && flow.path.length > 0) {
          if (finalDecision === "blocked") {
            visualizer.highlightBlockedPath(flow.path);
          } else {
            visualizer.highlightPath(flow.path);
          }
        }
      }, index * 300);
    });
  }

  updateEventLog(scenarioResult) {
    const eventLog = document.getElementById("event-log");
    eventLog.innerHTML = "";

    const flows = scenarioResult.flows || [];

    if (flows.length === 0) {
      eventLog.innerHTML = '<p class="log-empty">No events recorded</p>';
      return;
    }

    flows.forEach((flow, index) => {
      const entry = document.createElement("div");
      const decision = flow.decision || flow.final_decision || "unknown";
      const eventClass =
        decision === "blocked"
          ? "deny"
          : decision === "malware"
            ? "malware"
            : "allow";

      const timestamp = new Date(flow.timestamp).toLocaleTimeString();
      const reason =
        flow.reason ||
        flow.details?.fortinet_reason ||
        flow.details?.cisco_reason ||
        "N/A";

      entry.className = `log-entry ${eventClass}`;
      entry.innerHTML = `
                <span class="log-time">${timestamp}</span>
                <div class="log-message">
                    <strong>${flow.destination || "Traffic"}</strong>: ${reason}
                </div>
            `;
      eventLog.appendChild(entry);
    });
  }

  async resetSimulation() {
    try {
      const confirmed = confirm(
        "Reset all simulations? This will clear all results.",
      );
      if (!confirmed) return;

      await apiClient.reset();

      // Clear display
      document.querySelector("#results-table tbody").innerHTML = "";
      document.getElementById("event-log").innerHTML =
        '<p class="log-empty">No events yet. Run a scenario to see security events.</p>';
      visualizer.resetVisualization();

      // Reset stats
      document.getElementById("cisco-allowed").textContent = "0";
      document.getElementById("cisco-denied").textContent = "0";
      document.getElementById("fortinet-blocked").textContent = "0";
      document.getElementById("fortinet-allowed").textContent = "0";

      alert("Simulation reset successfully");
    } catch (error) {
      console.error("Failed to reset simulation:", error);
      alert("Error resetting simulation: " + error.message);
    }
  }
}

// Initialize dashboard when page loads
document.addEventListener("DOMContentLoaded", () => {
  const dashboard = new Dashboard();
});
