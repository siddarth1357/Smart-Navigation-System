import json

# Named Chennai locations with coordinates
raw_nodes = {
    "Marina Beach": (80.2837, 13.0542),
    "Chennai Central": (80.2718, 13.076),
    "T Nagar": (80.2341, 13.0418),
    "Kapaleeshwarar Temple": (80.2699, 13.0337),
    "Guindy National Park": (80.2293, 13.0036),
    "IIT Madras": (80.2336, 12.9915),
    "Phoenix Marketcity": (80.2168, 12.9914),
    "Egmore Museum": (80.2855, 13.0745),
    "Express Avenue Mall": (80.2384, 13.0526),
    "Saidapet": (80.2724, 12.9995)
}

nodes = {}
edges = []

# Assign unique IDs and full node structure
for i, (name, (lon, lat)) in enumerate(raw_nodes.items(), start=1):
    node_id = f"n{i}"
    nodes[node_id] = {
        "id": node_id,
        "name": name,
        "lat": lat,
        "lng": lon,
        "x": lon,
        "y": lat,
        "type": "landmark",
        "accessible": True
    }

# Sample edges between nearby locations
edges = [
    { "from": "n1", "to": "n2", "weight": 2.5 },
    { "from": "n2", "to": "n8", "weight": 1.2 },
    { "from": "n8", "to": "n3", "weight": 2.0 },
    { "from": "n3", "to": "n9", "weight": 1.5 },
    { "from": "n9", "to": "n4", "weight": 1.8 },
    { "from": "n4", "to": "n5", "weight": 2.2 },
    { "from": "n5", "to": "n6", "weight": 1.0 },
    { "from": "n6", "to": "n7", "weight": 1.3 },
    { "from": "n7", "to": "n10", "weight": 2.1 }
]

# Save to campus_nodes_edges.json
output = {
    "nodes": list(nodes.values()),
    "edges": edges
}

with open("data/campus_nodes_edges.json", "w") as f:
    json.dump(output, f, indent=2)

print("✅ Chennai nodes and edges saved")