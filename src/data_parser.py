import re

def clean_power_value(power_str):
    """
    Cleans and calculates total power from strings like:
    - '11kw*2' -> 22.0
    - '2.2kw+18kw' -> 20.2
    - '3kw' -> 3.0
    """
    if not power_str or power_str == "N/A":
        return 0.0
    
    # Extract all numbers (floats and integers)
    numbers = [float(n) for n in re.findall(r"\d*\.\d+|\d+", str(power_str))]
    
    if not numbers:
        return 0.0

    # Logic: If it contains a '*', treat as multiplier (e.g., 11kw*2)
    if '*' in power_str and len(numbers) >= 2:
        return numbers[0] * numbers[1]
    
    # Logic: If it contains a '+', sum all numbers (e.g., 2.2kw+18kw)
    if '+' in power_str:
        return sum(numbers)
        
    # Default: Return the first number found
    return numbers[0]

def process_equipment(raw_list):
    """
    Processes the raw config data to add calculated power values.
    Preserves all other fields (qty, capacity, etc.) automatically.
    """
    processed = []
    for item in raw_list:
        # Create a copy to maintain data integrity
        new_item = item.copy()
        
        # Calculate the numerical power value for internal logic/validation
        new_item['power_val'] = clean_power_value(item.get('power', ''))
        
        # Ensure 'qty' and 'capacity_kg_h' exist (default to 1 and 0 if missing)
        new_item.setdefault('qty', 1)
        new_item.setdefault('capacity_kg_h', 0)
        
        processed.append(new_item)
    return processed