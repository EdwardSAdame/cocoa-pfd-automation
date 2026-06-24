# src/symbols.py
import win32com.client
import pythoncom

# --- Helper functions for drawing ---

def draw_tank(model_space, x, y):
    center = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+250), float(y+250), 0.0])
    return model_space.AddCircle(center, 250)

def draw_pump(model_space, x, y):
    # Triangle pointing right
    points = [float(x), float(y), float(x+500), float(y+250), float(x), float(y+500), float(x), float(y)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    poly = model_space.AddLightWeightPolyline(points_array)
    poly.Closed = True
    return poly

def draw_roaster(model_space, x, y):
    # Box with a circle inside (thermal equipment)
    box = draw_default_box(model_space, x, y)
    center = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+250), float(y+250), 0.0])
    model_space.AddCircle(center, 150)
    return box

def draw_mixer(model_space, x, y):
    # Circle with an 'X' (Agitator)
    circle = draw_tank(model_space, x, y)
    # Add agitator lines
    p1 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+100), float(y+100), 0.0])
    p2 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+400), float(y+400), 0.0])
    model_space.AddLine(p1, p2)
    p3 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+100), float(y+400), 0.0])
    p4 = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [float(x+400), float(y+100), 0.0])
    model_space.AddLine(p3, p4)
    return circle

def draw_crusher(model_space, x, y):
    # Funnel shape (trapezoid)
    points = [float(x), float(y+500), float(x+500), float(y+500), float(x+400), float(y), float(x+100), float(y), float(x), float(y+500)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    poly = model_space.AddLightWeightPolyline(points_array)
    poly.Closed = True
    return poly

def draw_default_box(model_space, x, y):
    points = [float(x), float(y), float(x+500), float(y), float(x+500), float(y+500), float(x), float(y+500), float(x), float(y)]
    points_array = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, points)
    poly = model_space.AddLightWeightPolyline(points_array)
    poly.Closed = True
    return poly

# --- Dispatcher ---

def draw_symbol(model_space, symbol_type, x, y):
    """Routes the drawing command to the correct symbol function."""
    mapping = {
        "tank": draw_tank,
        "pump": draw_pump,
        "roaster": draw_roaster,
        "mixer": draw_mixer,
        "crusher": draw_crusher
    }
    # Return the specific function or default to box
    func = mapping.get(symbol_type, draw_default_box)
    return func(model_space, x, y)