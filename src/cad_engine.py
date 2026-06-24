# src/cad_engine.py
import win32com.client
import pythoncom
from constants import TEXT_HEIGHT, LAYER_EQUIPMENT
from src.symbols import draw_symbol

def ensure_layer(doc, layer_name):
    """Checks if a layer exists, if not, creates it."""
    try:
        doc.Layers.Item(layer_name)
    except:
        doc.Layers.Add(layer_name)

def get_cad_application():
    try:
        return win32com.client.GetActiveObject("AutoCAD.Application")
    except Exception as e:
        print(f"Error connecting to AutoCAD: {e}")
        return None

def draw_equipment(model_space, name, power, position, symbol_type):
    x, y, z = position
    doc = model_space.Application.ActiveDocument # Get doc reference
    
    # Ensure layer exists
    ensure_layer(doc, LAYER_EQUIPMENT)
    
    # 1. Draw Symbol
    try:
        rect = draw_symbol(model_space, symbol_type, x, y)
        rect.Layer = LAYER_EQUIPMENT
    except Exception as e:
        print(f"CRITICAL: Symbol drawing failed for {name}: {e}")
        return None

    # 2. Add Text with Left Alignment
    try:
        # Insertion point remains relative to the symbol
        insertion_point = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x), float(y - 300), 0.0])
        label_text = f"{name}\nPower: {power}"
        
        mtext = model_space.AddMText(insertion_point, 1500.0, label_text)
        mtext.Layer = LAYER_EQUIPMENT
        mtext.Height = float(TEXT_HEIGHT)
        
        # AttachmentPoint 1 = Top Left (aligns text to the left)
        mtext.AttachmentPoint = 1 
    except Exception as e:
        print(f"Warning: Could not add text: {e}")
    
    return rect