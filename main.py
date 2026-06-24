# main.py
import sys
import os
import time 

# Robust path handling to ensure Python finds the 'src' folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import EQUIPMENT_DATA, Y_SPACING
from src.data_parser import process_equipment
from src.cad_engine import get_cad_application, draw_equipment
from src.topology import draw_connections
from src.reporting import add_bom_table
from src.mass_balance import validate_mass_balance
from constants import X_SPACING

def main():
    # 1. Connect to AutoCAD
    acad = get_cad_application()
    if not acad: 
        print("Failed to connect to AutoCAD. Ensure it is open.")
        return
    
    # 2. Clean the data
    data = process_equipment(EQUIPMENT_DATA)
    
    # 3. Validate Mass Balance
    validate_mass_balance(data)
    
    # 4. Draw the process
    try:
        if acad.ActiveDocument is None:
            print("CRITICAL: AutoCAD is open, but no active document (drawing) was found.")
            return

        ms = acad.ActiveDocument.ModelSpace
        print(f"Drawing {len(data)} items using intelligent positioning...")
        
        # Tracker for piping and positioning
        id_to_pos = {} 
        main_line_counter = 0
        
        for item in data:
            level = item.get('level', 0)
            item_id = item['id']
            
            # POSITIONAL LOGIC: Branch-Aware
            if level == 0:
                # Main line: Increment linearly
                x = main_line_counter * X_SPACING
                main_line_counter += 1
            else:
                # Branch: Find the Parent (machine that outputs to this one)
                parent = next((p for p in data if item_id in p.get('outputs', [])), None)
                
                if parent and parent['id'] in id_to_pos:
                    # Place relative to parent's X, plus a half-spacing offset
                    x = id_to_pos[parent['id']][0] + (X_SPACING * 0.5)
                else:
                    # Fallback if parent not found
                    x = main_line_counter * X_SPACING
                    main_line_counter += 1
            
            y = float(level * Y_SPACING)
            pos = (float(x), y, 0.0)
            
            # Draw the equipment
            draw_equipment(
                ms, 
                item['tag'], 
                item['name'], 
                item['power_val'], 
                pos, 
                item['type']
            )
            
            # Store the position for the piping logic
            id_to_pos[item_id] = (x, y)
            
            # Increased sleep to 0.3s to allow AutoCAD COM to process commands
            time.sleep(0.3) 
        
        # 5. Draw the piping/connections
        print("Drawing piping network...")
        draw_connections(ms, data, id_to_pos)
        
        # 6. Draw the Bill of Materials Table
        print("Adding Bill of Materials to drawing...")
        # Position the table at (0, -3000) to ensure it stays below the deepest branch (-2)
        add_bom_table(ms, data, 0.0, -3000.0)
            
        print("Process Flow Diagram generation complete.")
        
    except Exception as e:
        print(f"An error occurred during drawing: {e}")

if __name__ == "__main__":
    main()