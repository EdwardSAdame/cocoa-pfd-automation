# main.py
import sys
import os
import time  # 1. Added import for stability

# Robust path handling to ensure Python finds the 'src' folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import EQUIPMENT_DATA, Y_SPACING
from src.data_parser import process_equipment
from src.cad_engine import get_cad_application, draw_equipment
from src.topology import draw_connections
from constants import X_SPACING

def main():
    # 1. Connect to AutoCAD
    acad = get_cad_application()
    if not acad: 
        print("Failed to connect to AutoCAD. Ensure it is open.")
        return
    
    # 2. Clean the data
    data = process_equipment(EQUIPMENT_DATA)
    
    # 3. Draw the process
    try:
        # Check if we have an active document
        if acad.ActiveDocument is None:
            print("CRITICAL: AutoCAD is open, but no active document (drawing) was found.")
            return

        ms = acad.ActiveDocument.ModelSpace
        print(f"Drawing {len(data)} items...")
        
        # Tracker for piping logic
        positions_map = {} 
        
        for i, item in enumerate(data):
            # Calculate position: X moves linearly, Y is determined by the 'level'
            level = item.get('level', 0)
            pos = (float(i * X_SPACING), float(level * Y_SPACING), 0.0)
            
            # Draw the equipment
            draw_equipment(ms, item['name'], item['power_val'], pos, item['type'])
            
            # Store the position for the piping logic
            positions_map[item['id']] = (pos[0], pos[1]) 
            
            # 2. Add breathing room for AutoCAD to prevent 'Rejected' errors
            time.sleep(0.1) 
        
        # 4. Draw the piping/connections
        print("Drawing piping network...")
        draw_connections(ms, data, positions_map)
            
        print("Process Flow Diagram generation complete.")
        
    except Exception as e:
        print(f"An error occurred during drawing: {e}")

if __name__ == "__main__":
    main()