# main.py
import sys
import os

# Robust path handling to ensure Python finds the 'src' folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import EQUIPMENT_DATA
from src.data_parser import process_equipment
from src.cad_engine import get_cad_application, draw_equipment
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
        ms = acad.ActiveDocument.ModelSpace
        print(f"Drawing {len(data)} items...")
        
        for i, item in enumerate(data):
            # Calculate position using the constant from constants.py
            pos = (float(i * X_SPACING), 0.0, 0.0)
            
            # Draw using the item's processed power value
            # Ensure the function matches the signature we finalized
            draw_equipment(ms, item['name'], item['power_val'], pos)
            
        print("Process Flow Diagram generation complete.")
        
    except Exception as e:
        print(f"An error occurred during drawing: {e}")

if __name__ == "__main__":
    main()