# src/topology.py
import win32com.client
import pythoncom
from constants import LAYER_PIPES

def ensure_layer(doc, layer_name):
    try:
        doc.Layers.Item(layer_name)
    except:
        doc.Layers.Add(layer_name)

def draw_pipe(model_space, start_pos, end_pos):
    sx, sy = start_pos
    ex, ey = end_pos
    doc = model_space.Application.ActiveDocument
    
    # Ensure pipe layer exists
    ensure_layer(doc, LAYER_PIPES)
    
    points = [float(sx + 500), float(sy + 250), 
              float(ex), float(ey + 250)]
    
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    
    try:
        pipe = model_space.AddLightWeightPolyline(points_array)
        pipe.Layer = LAYER_PIPES
        return pipe
    except Exception as e:
        print(f"Could not draw pipe: {e}")
        return None

def draw_connections(model_space, data, positions_map):
    for item in data:
        source_id = item['id']
        outputs = item.get('outputs', [])
        for target_id in outputs:
            if source_id in positions_map and target_id in positions_map:
                start = positions_map[source_id]
                end = positions_map[target_id]
                draw_pipe(model_space, start, end)