# config.py

X_SPACING = 2500 
Y_SPACING = 1500

# Capacity added in kg/h [cite: 8, 9, 10]
# yield_factor: efficiency of the machine (1.0 = 100% efficient)
# split_ratios: (optional) for splitters/presses, defines how mass is divided among outputs
EQUIPMENT_DATA = [
    {"id": 1, "tag": "H-101", "name": "Hoist+Quantitative Discharge", "power": "0.9kw", "qty": 1, "capacity_kg_h": 300, "yield_factor": 1.0, "type": "hoist", "outputs": [2], "level": 0},
    {"id": 2, "tag": "R-201", "name": "Roasting machine", "power": "56kw", "qty": 1, "capacity_kg_h": 300, "yield_factor": 1.0, "type": "roaster", "outputs": [3], "level": 0},
    {"id": 3, "tag": "C-202", "name": "Cooling belt", "power": "1.1kw", "qty": 1, "capacity_kg_h": 300, "yield_factor": 1.0, "type": "conveyor", "outputs": [4], "level": 0},
    {"id": 4, "tag": "H-102", "name": "Hoist+Storage hopper", "power": "0.15kw", "qty": 1, "capacity_kg_h": 300, "yield_factor": 1.0, "type": "hoist", "outputs": [5], "level": 0},
    # Peeling machine: Splits to Picking table (6) and Shell Storage (18)
    {"id": 5, "tag": "P-301", "name": "Cocoa bean peeling machine", "power": "2.43kw", "qty": 1, "capacity_kg_h": 300, "yield_factor": 1.0, "split_ratios": [0.8, 0.2], "type": "peeler", "outputs": [6, 18], "level": 0},
    {"id": 6, "tag": "T-302", "name": "Picking table", "power": "0.75kw", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "table", "outputs": [7], "level": 0},
    {"id": 7, "tag": "H-103", "name": "Hoist+Quantitative discharge", "power": "0.9kw", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "hoist", "outputs": [8], "level": 0},
    {"id": 8, "tag": "G-401", "name": "Cocoa beans grinder", "power": "11kw*2", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "grinder", "outputs": [9], "level": 0},
    {"id": 9, "tag": "TK-501", "name": "Cocoa paste storage tank", "power": "N/A", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "tank", "outputs": [10], "level": 0},
    {"id": 10, "tag": "P-601", "name": "Pump", "power": "3kw", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "pump", "outputs": [11], "level": 0},
    {"id": 11, "tag": "M-701", "name": "Cocoa paste mixer", "power": "2.2kw+18kw", "qty": 1, "capacity_kg_h": 240, "yield_factor": 1.0, "type": "mixer", "outputs": [12], "level": 0},
    # Pressing machine: Splits flow to Butter (ID 13) and Cake (ID 15) 
    {"id": 12, "tag": "PR-801", "name": "Cocoa butter pressing machine", "power": "3kw", "qty": 3, "capacity_kg_h": 240, "yield_factor": 1.0, "split_ratios": [0.4, 0.6], "type": "press", "outputs": [13, 15], "level": 0},
    # Butter Stream (Level 1)
    {"id": 13, "tag": "P-602", "name": "Pump", "power": "3kw", "qty": 1, "capacity_kg_h": 96, "yield_factor": 1.0, "type": "pump", "outputs": [14], "level": 1},
    {"id": 14, "tag": "M-702", "name": "Cocoa butter insulated mixer", "power": "2.2kw+18kw", "qty": 1, "capacity_kg_h": 96, "yield_factor": 1.0, "type": "mixer", "outputs": [], "level": 1},
    # Powder Stream (Level -1)
    {"id": 15, "tag": "CR-901", "name": "Cocoa cake crusher machine", "power": "7.5kw", "qty": 1, "capacity_kg_h": 144, "yield_factor": 1.0, "type": "crusher", "outputs": [16], "level": -1},
    {"id": 16, "tag": "G-402", "name": "Cocoa powder grinder machine", "power": "15kw", "qty": 1, "capacity_kg_h": 144, "yield_factor": 1.0, "type": "grinder", "outputs": [17], "level": -1},
    {"id": 17, "tag": "PK-902", "name": "Packing machine", "power": "3kw", "qty": 1, "capacity_kg_h": 144, "yield_factor": 1.0, "type": "packer", "outputs": [], "level": -1},
    # Waste Stream (Level -2)
    {"id": 18, "tag": "S-901", "name": "Shell storage bin", "power": "0kw", "qty": 1, "capacity_kg_h": 60, "yield_factor": 1.0, "type": "tank", "outputs": [], "level": -2}
]