# config.py

X_SPACING = 2500 
Y_SPACING = 1500 # Vertical distance between levels

EQUIPMENT_DATA = [
    {"id": 1, "name": "Hoist+Quantitative Discharge", "power": "0.9kw", "type": "hoist", "outputs": [2], "level": 0},
    {"id": 2, "name": "Roasting machine", "power": "56kw", "type": "roaster", "outputs": [3], "level": 0},
    {"id": 3, "name": "Cooling belt", "power": "1.1kw", "type": "conveyor", "outputs": [4], "level": 0},
    {"id": 4, "name": "Hoist+Storage hopper+Electromagnetic discharge", "power": "0.15kw", "type": "hoist", "outputs": [5], "level": 0},
    {"id": 5, "name": "Cocoa bean peeling machine", "power": "2.43kw", "type": "peeler", "outputs": [6], "level": 0},
    {"id": 6, "name": "Picking table", "power": "0.75kw", "type": "table", "outputs": [7], "level": 0},
    {"id": 7, "name": "Hoist+Quantitative discharge", "power": "0.9kw", "type": "hoist", "outputs": [8], "level": 0},
    {"id": 8, "name": "Cocoa beans grinder", "power": "11kw*2", "type": "grinder", "outputs": [9], "level": 0},
    {"id": 9, "name": "Cocoa paste storage tank", "power": "N/A", "type": "tank", "outputs": [10], "level": 0},
    {"id": 10, "name": "Pump", "power": "3kw", "type": "pump", "outputs": [11], "level": 0},
    {"id": 11, "name": "Cocoa paste mixer", "power": "2.2kw+18kw", "type": "mixer", "outputs": [12], "level": 0},
    {"id": 12, "name": "Cocoa butter pressing machine", "power": "3kw", "type": "press", "outputs": [13, 15], "level": 0},
    # Butter Stream (Level 1)
    {"id": 13, "name": "Pump", "power": "3kw", "type": "pump", "outputs": [14], "level": 1},
    {"id": 14, "name": "Cocoa butter insulated mixer", "power": "2.2kw+18kw", "type": "mixer", "outputs": [], "level": 1},
    # Powder Stream (Level -1)
    {"id": 15, "name": "Cocoa cake crusher machine", "power": "7.5kw", "type": "crusher", "outputs": [16], "level": -1},
    {"id": 16, "name": "Cocoa powder grinder machine", "power": "15kw", "type": "grinder", "outputs": [17], "level": -1},
    {"id": 17, "name": "Packing machine", "power": "3kw", "type": "packer", "outputs": [], "level": -1}
]