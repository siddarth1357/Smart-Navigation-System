class Graph {
  constructor() {
    this.nodes = new Map(); // Map of nodeId to node data
    this.adjacencyList = new Map(); // Map of nodeId to array of edges
  }

  addNode(node) {
    this.nodes.set(node.id, node);
    if (!this.adjacencyList.has(node.id)) {
      this.adjacencyList.set(node.id, []);
    }
  }

  addEdge(edge) {
    // Add edge from -> to
    if (!this.adjacencyList.has(edge.from)) {
      this.adjacencyList.set(edge.from, []);
    }
    this.adjacencyList.get(edge.from).push({
      to: edge.to,
      weight: edge.weight,
      accessible: edge.accessible ?? true
    });

    // Add reverse edge to -> from (undirected graph)
    if (!this.adjacencyList.has(edge.to)) {
      this.adjacencyList.set(edge.to, []);
    }
    this.adjacencyList.get(edge.to).push({
      to: edge.from,
      weight: edge.weight,
      accessible: edge.accessible ?? true
    });
  }
}

// Create a global graph instance
const graph = new Graph();

// Debug: log all nodes and their edges
window.addEventListener("load", () => {
  graph.nodes.forEach((node, nodeId) => {
    const edges = graph.adjacencyList.get(nodeId);
    console.log(`Node ID=${nodeId}, Name=${node.name}, Edges:`, edges);
  });
});