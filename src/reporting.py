# src/reporting.py
import win32com.client
import pythoncom
from constants import TEXT_HEIGHT, LAYER_EQUIPMENT

def add_bom_table(model_space, data, x, y):
    """Generates a Bill of Materials table in AutoCAD using robust SetCellValue logic."""
    try:
        doc = model_space.Application.ActiveDocument
    except Exception as e:
        print(f"Error accessing document for table: {e}")
        return None
    
    num_rows = len(data) + 1
    num_cols = 5  # Tag, Description, Qty, Capacity, Power
    
    row_height = float(TEXT_HEIGHT) * 2.5 
    col_width = 1600
    
    insertion_point = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x), float(y), 0.0])
    
    try:
        # Create Table
        table = model_space.AddTable(insertion_point, num_rows, num_cols, row_height, col_width)
        table.Layer = LAYER_EQUIPMENT
        table.RegenerateTableSuppressed = True 
        
        # Set Text Height
        table.SetTextHeight(2, float(TEXT_HEIGHT)) # HeaderRow
        table.SetTextHeight(1, float(TEXT_HEIGHT)) # DataRow
        
        # 1. Define Headers using SetCellValue (More robust than SetText)
        headers = ["TAG", "DESCRIPTION", "QTY", "CAPACITY", "POWER"]
        for col, title in enumerate(headers):
            table.SetCellValue(0, col, title)
        
        # 2. Populate Data using SetCellValue
        ALIGN_MIDDLE_LEFT = 4 
        
        for i, item in enumerate(data):
            row = i + 1
            
            # Fill cells
            table.SetCellValue(row, 0, item.get('tag', 'N/A'))
            table.SetCellValue(row, 1, item.get('name', 'N/A'))
            table.SetCellValue(row, 2, str(item.get('qty', '1')))
            
            # Format capacity
            cap = item.get('capacity_kg_h', 0)
            table.SetCellValue(row, 3, f"{cap} kg/h" if cap > 0 else "N/A")
            
            table.SetCellValue(row, 4, item.get('power', 'N/A'))
            
            # Apply alignment
            for col in range(num_cols):
                table.SetCellAlignment(row, col, ALIGN_MIDDLE_LEFT)
        
        # Apply alignment to headers
        for col in range(num_cols):
            table.SetCellAlignment(0, col, ALIGN_MIDDLE_LEFT)
            
        table.RegenerateTableSuppressed = False
        return table
        
    except Exception as e:
        print(f"Error creating BOM table: {e}")
        return None