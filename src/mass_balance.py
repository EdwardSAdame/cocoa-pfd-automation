# src/mass_balance.py

def validate_mass_balance(data):
    """
    Validates mass flow through the system, accounting for yield losses
    and stream splits (presses).
    """
    print("\n--- Starting Engineering Mass Balance Simulation ---")
    
    # Create a lookup map for easy access
    lookup = {item['id']: item for item in data}
    issues_found = 0
    
    for item in data:
        source_id = item['id']
        source_cap = item.get('capacity_kg_h', 0)
        
        # Skip if machine is not involved in mass flow
        if source_cap == 0:
            continue
            
        # 1. Calculate Potential Output after Yield Losses
        # Example: 300kg/h * 0.8 yield = 240kg/h output
        yield_factor = item.get('yield_factor', 1.0)
        potential_output = source_cap * yield_factor
        
        # 2. Get Split Ratios (if any)
        # Defaults to [1.0] if there is only 1 output
        split_ratios = item.get('split_ratios', [1.0] * len(item.get('outputs', [])))
        
        outputs = item.get('outputs', [])
        
        for i, target_id in enumerate(outputs):
            target_item = lookup.get(target_id)
            if target_item:
                # 3. Calculate expected flow for this specific branch
                ratio = split_ratios[i] if i < len(split_ratios) else 1.0
                expected_flow = potential_output * ratio
                
                target_cap = target_item.get('capacity_kg_h', 0)
                
                # 4. Check for Bottlenecks
                # Use a small tolerance (1.0 kg/h) for floating point math
                if abs(expected_flow - target_cap) > 1.0:
                    print(f"WARNING: Bottleneck detected at {item['tag']} -> {target_item['tag']}")
                    print(f"  Expected Flow: {expected_flow:.1f} kg/h")
                    print(f"  Target Rated Capacity: {target_cap:.1f} kg/h")
                    print("  Action: Check for buffer capacity or machine mismatch.\n")
                    issues_found += 1
    
    if issues_found == 0:
        print("Mass Balance Simulation: PASSED (Design is physically consistent).\n")
    else:
        print(f"Mass Balance Simulation: COMPLETED with {issues_found} potential design issues.\n")