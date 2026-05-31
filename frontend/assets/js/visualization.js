// Network Visualization using Cytoscape.js

class NetworkVisualizer {
  constructor(containerSelector = "#cy") {
    this.container = document.querySelector(containerSelector);
    this.cy = null;
    this.animatingFlows = new Set();
    this.initializeCytoscape();
  }

  initializeCytoscape() {
    const elements = [
      // Nodes
      { data: { id: "Source", label: "User/Source" } },
      { data: { id: "Cisco-ASA", label: "Cisco ASA" } },
      { data: { id: "Fortinet-FortiGate", label: "Fortinet FortiGate" } },
      { data: { id: "Destination", label: "Destination" } },
      { data: { id: "Dropped", label: "Blocked/Dropped" } },

      // Edges
      {
        data: {
          id: "Source-Cisco-ASA",
          source: "Source",
          target: "Cisco-ASA",
          label: "Initial Check",
        },
      },
      {
        data: {
          id: "Cisco-ASA-Fortinet-FortiGate",
          source: "Cisco-ASA",
          target: "Fortinet-FortiGate",
          label: "Filtered Traffic",
        },
      },
      {
        data: {
          id: "Fortinet-FortiGate-Destination",
          source: "Fortinet-FortiGate",
          target: "Destination",
          label: "Inspected Traffic",
        },
      },
      {
        data: {
          id: "Cisco-ASA-Dropped",
          source: "Cisco-ASA",
          target: "Dropped",
          label: "Blocked by Cisco",
        },
      },
      {
        data: {
          id: "Fortinet-FortiGate-Dropped",
          source: "Fortinet-FortiGate",
          target: "Dropped",
          label: "Blocked by Fortinet",
        },
      },
    ];

    this.cy = cytoscape({
      container: this.container,
      elements: elements,
      style: [
        {
          selector: "node",
          style: {
            content: "data(label)",
            "text-valign": "center",
            "text-halign": "center",
            "background-color": "#0066cc",
            color: "#fff",
            width: "100px",
            height: "80px",
            "font-size": "12px",
            "text-wrap": "wrap",
            padding: "10px",
          },
        },
        {
          selector: "node#Source",
          style: {
            "background-color": "#666",
          },
        },
        {
          selector: "node#Cisco-ASA",
          style: {
            "background-color": "#0066cc",
          },
        },
        {
          selector: "node#Fortinet-FortiGate",
          style: {
            "background-color": "#ff6600",
          },
        },
        {
          selector: "node#Destination",
          style: {
            "background-color": "#00aa44",
          },
        },
        {
          selector: "node#Dropped",
          style: {
            "background-color": "#cc0000",
          },
        },
        {
          selector: "edge",
          style: {
            "target-arrow-shape": "triangle",
            "line-color": "#999",
            "target-arrow-color": "#999",
            width: 2,
            label: "data(label)",
            "font-size": "10px",
            "edge-text-rotation": "autorotate",
            "curve-style": "bezier",
          },
        },
        {
          selector: "edge.active-traffic",
          style: {
            "line-color": "#00aa44",
            "target-arrow-color": "#00aa44",
            width: 4,
            "z-index": 1000,
          },
        },
        {
          selector: "edge.blocked-traffic",
          style: {
            "line-color": "#cc0000",
            "target-arrow-color": "#cc0000",
            width: 4,
            "z-index": 1000,
          },
        },
      ],
      layout: {
        name: "breadthfirst",
        directed: true,
        spacingFactor: 2,
        avoidOverlap: true,
        roots: ["#Source"],
      },
    });
  }

  normalizeNodeId(nodeId) {
    const mapping = {
      Source: "Source",
      source: "Source",
      "Cisco-ASA": "Cisco-ASA",
      Cisco: "Cisco-ASA",
      cisco: "Cisco-ASA",
      "Fortinet-FortiGate": "Fortinet-FortiGate",
      Fortinet: "Fortinet-FortiGate",
      fortinet: "Fortinet-FortiGate",
      Destination: "Destination",
      destination: "Destination",
      Dropped: "Dropped",
      dropped: "Dropped",
    };
    return mapping[nodeId] || nodeId;
  }

  animatePath(path, isBlocked = false) {
    if (!path || path.length < 2) return;

    const flowId = `flow_${Date.now()}_${Math.random()}`;
    this.animatingFlows.add(flowId);

    for (let i = 0; i < path.length - 1; i++) {
      const fromNode = this.normalizeNodeId(path[i]);
      const toNode = this.normalizeNodeId(path[i + 1]);

      // Find the edge
      const edge = this.cy.edges().stdFilter((e) => {
        return e.source().id() === fromNode && e.target().id() === toNode;
      });

      if (edge.length > 0) {
        const delay = i * 300;
        const edgeClass = isBlocked ? "blocked-traffic" : "active-traffic";

        setTimeout(() => {
          edge.addClass(edgeClass);
        }, delay);

        // Remove highlight after animation
        setTimeout(() => {
          edge.removeClass(edgeClass);
        }, delay + 1500);
      }
    }

    // Clean up flow tracking
    setTimeout(
      () => {
        this.animatingFlows.delete(flowId);
      },
      path.length * 300 + 1500,
    );
  }

  highlightPath(devices) {
    this.animatePath(devices, false);
  }

  highlightBlockedPath(devices) {
    this.animatePath(devices, true);
  }

  resetVisualization() {
    this.cy.edges().removeClass("active-traffic blocked-traffic");
    this.animatingFlows.clear();
  }
}

// Create global visualizer instance
const visualizer = new NetworkVisualizer();
