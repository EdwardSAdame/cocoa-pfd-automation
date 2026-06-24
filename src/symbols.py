# src/symbols.py
import win32com.client
import pythoncom

# --- Helper to prevent 'Property can not be set' crashes ---
def set_safe_closed(obj):
    """Safely attempts to close a polyline, ignoring errors if AutoCAD is busy."""
    try:
        obj.Closed = True
    except:
        # If AutoCAD is busy, skip this property assignment. 
        # The line will still be drawn correctly.
        pass

# --- Drawing functions ---

def draw_tank(model_space, x, y, layer):
    center = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+250), float(y+250), 0.0])
    obj = model_space.AddCircle(center, 250)
    obj.Layer = layer
    return obj

def draw_pump(model_space, x, y, layer):
    points = [float(x), float(y), float(x+500), float(y+250), float(x), float(y+500), float(x), float(y)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    obj = model_space.AddLightWeightPolyline(points_array)
    obj.Layer = layer
    set_safe_closed(obj)
    return obj

def draw_roaster(model_space, x, y, layer):
    box = draw_default_box(model_space, x, y, layer)
    center = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+250), float(y+250), 0.0])
    circle = model_space.AddCircle(center, 150)
    circle.Layer = layer
    return box

def draw_mixer(model_space, x, y, layer):
    # Circle with an 'X' (Agitator)
    circle = draw_tank(model_space, x, y, layer)
    p1 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+100), float(y+100), 0.0])
    p2 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+400), float(y+400), 0.0])
    l1 = model_space.AddLine(p1, p2)
    l1.Layer = layer
    p3 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+100), float(y+400), 0.0])
    p4 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+400), float(y+100), 0.0])
    l2 = model_space.AddLine(p3, p4)
    l2.Layer = layer
    return circle

def draw_crusher(model_space, x, y, layer):
    points = [float(x), float(y+500), float(x+500), float(y+500), float(x+400), float(y), float(x+100), float(y), float(x), float(y+500)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    obj = model_space.AddLightWeightPolyline(points_array)
    obj.Layer = layer
    set_safe_closed(obj)
    return obj

def draw_default_box(model_space, x, y, layer):
    points = [float(x), float(y), float(x+500), float(y), float(x+500), float(y+500), float(x), float(y+500), float(x), float(y)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    obj = model_space.AddLightWeightPolyline(points_array)
    obj.Layer = layer
    set_safe_closed(obj)
    return obj

def draw_symbol(model_space, symbol_type, x, y, layer):
    mapping = {
        "tank": draw_tank,
        "pump": draw_pump,
        "roaster": draw_roaster,
        "mixer": draw_mixer,
        "crusher": draw_crusher
    }
    func = mapping.get(symbol_type, draw_default_box)
    return func(model_space, x, y, layer)