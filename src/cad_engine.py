# src/cad_engine.py
import win32com.client
import pythoncom
import time
from constants import TEXT_HEIGHT, LAYER_EQUIPMENT
from src.symbols import draw_symbol

def safe_com_call(func, *args, **kwargs):
    """Retries a COM call if it gets rejected by the callee (AutoCAD is busy)."""
    for attempt in range(5):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            # If the error is related to AutoCAD being busy/rejected, wait and retry
            if "rejected" in str(e).lower() or "busy" in str(e).lower():
                time.sleep(0.5) 
            else:
                # If it's a different, critical error, stop and raise it
                raise e
    return None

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

def draw_equipment(model_space, tag, name, power, position, symbol_type):
    """Draws equipment, with added resilience checks for the connection."""
    if not model_space:
        print("CRITICAL: model_space object is invalid or disconnected.")
        return None
        
    x, y, z = position
    
    try:
        doc = model_space.Application.ActiveDocument
    except Exception as e:
        print(f"CRITICAL: Could not reach AutoCAD Document. Is the drawing open? {e}")
        return None
    
    ensure_layer(doc, LAYER_EQUIPMENT)
    
    # 1. Draw Symbol
    try:
        symbol_obj = draw_symbol(model_space, symbol_type, x, y, LAYER_EQUIPMENT)
    except Exception as e:
        print(f"CRITICAL: Symbol drawing failed for {tag} ({name}): {e}")
        return None

    # 2. Add Text using safe_com_call to prevent 'call rejected' crashes
    try:
        insertion_point = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x), float(y - 300), 0.0])
        label_text = f"{tag}\n{name}\nPower: {power}"
        
        # Use safe_com_call instead of direct AddMText
        mtext = safe_com_call(model_space.AddMText, insertion_point, 1500.0, label_text)
        
        if mtext:
            mtext.Layer = LAYER_EQUIPMENT
            mtext.Height = float(TEXT_HEIGHT)
            mtext.AttachmentPoint = 1 
        else:
            print(f"Warning: Could not create MText for {tag} after retries.")
            
    except Exception as e:
        print(f"Warning: Could not add text for {tag}: {e}")
    
    return symbol_obj