import win32com.client
import pythoncom
from constants import TEXT_HEIGHT, LAYER_EQUIPMENT

def get_cad_application():
    try:
        return win32com.client.GetActiveObject("AutoCAD.Application")
    except Exception as e:
        print(f"Error connecting to AutoCAD: {e}")
        return None

def draw_equipment(model_space, name, power, position):
    x, y, z = position
    
    # 1. Draw the box
    raw_points = [float(x), float(y), 
                  float(x+500), float(y), 
                  float(x+500), float(y+500), 
                  float(x), float(y+500), 
                  float(x), float(y)]
    
    try:
        points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, raw_points)
        rect = model_space.AddLightWeightPolyline(points_array)
        rect.Closed = True
        rect.Layer = LAYER_EQUIPMENT
    except Exception as e:
        print(f"CRITICAL: AddLightWeightPolyline failed: {e}")
        return None

    # 2. Add text using MText (supports newlines and is more robust)
    try:
        # Define the insertion point as a Variant array of doubles
        insertion_point = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x), float(y + 600), 0.0])
        label_text = f"{name}\nPower: {power}"
        
        # AddMText(InsertionPoint, Width, TextString)
        # Width of 1000 is arbitrary, adjust if the text wraps weirdly
        mtext = model_space.AddMText(insertion_point, 1000.0, label_text)
        mtext.Layer = LAYER_EQUIPMENT
        mtext.Height = float(TEXT_HEIGHT) # Explicitly set height
    except Exception as e:
        print(f"Warning: Could not add text: {e}")
    
    return rect