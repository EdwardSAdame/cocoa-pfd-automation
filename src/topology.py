# src/topology.py
import win32com.client
import pythoncom
from constants import LAYER_PIPES, TEXT_HEIGHT

def ensure_layer(doc, layer_name):
    try:
        doc.Layers.Item(layer_name)
    except:
        doc.Layers.Add(layer_name)

def draw_pipe(model_space, start_pos, end_pos, stream_id, flow_rate):
    """Draws a pipe and labels it with its calculated flow rate."""
    sx, sy = start_pos
    ex, ey = end_pos
    doc = model_space.Application.ActiveDocument
    ensure_layer(doc, LAYER_PIPES)
    
    start_x, start_y = float(sx + 500), float(sy + 250)
    end_x, end_y = float(ex), float(ey + 250)
    
    points = [start_x, start_y, end_x, end_y]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    
    try:
        pipe = model_space.AddLightWeightPolyline(points_array)
        pipe.Layer = LAYER_PIPES
        
        mid_x = (start_x + end_x) / 2
        mid_y = (start_y + end_y) / 2
        insert_point = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [mid_x, mid_y, 0.0])
        
        # Label format now uses the specific branch flow_rate
        label_text = f"{stream_id} | {flow_rate:.0f} kg/h"
        
        label = model_space.AddText(label_text, insert_point, float(TEXT_HEIGHT) * 0.8)
        label.Layer = LAYER_PIPES
        return pipe
    except Exception as e:
        print(f"Could not draw pipe: {e}")
        return None

def draw_connections(model_space, data, positions_map):
    """Iterates through equipment and draws piping with CORRECTED flow rates."""
    lookup = {item['id']: item for item in data}
    
    for item in data:
        source_id = item['id']
        outputs = item.get('outputs', [])
        if not outputs:
            continue
            
        # 1. Calculate TOTAL output based on yield factor
        # Example: 300kg/h * 0.8 yield = 240kg/h total output
        total_output = item.get('capacity_kg_h', 0) * item.get('yield_factor', 1.0)
        
        # 2. Get Split ratios (if any)
        # Defaults to a list of 1.0s if no splitting is needed
        split_ratios = item.get('split_ratios', [1.0] * len(outputs))
        
        for i, target_id in enumerate(outputs):
            if source_id in positions_map and target_id in positions_map:
                # 3. Calculate SPECIFIC branch flow
                # Example: 240kg/h * 0.8 (for picking table) = 192kg/h
                branch_flow = total_output * split_ratios[i]
                
                stream_id = f"S-{source_id}-{target_id}"
                
                # Draw the pipe with the CALCULATED branch flow
                draw_pipe(model_space, positions_map[source_id], positions_map[target_id], stream_id, branch_flow)