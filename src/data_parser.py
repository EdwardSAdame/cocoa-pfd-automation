import re

def clean_power_value(power_str):
    if not power_str or power_str == "N/A":
        return 0.0
    numbers = [float(n) for n in re.findall(r"\d*\.\d+|\d+", str(power_str))]
    if len(numbers) >= 2 and '*' in power_str:
        return numbers[0] * numbers[1]
    return numbers[0] if numbers else 0.0

def process_equipment(raw_list):
    processed = []
    for item in raw_list:
        # Create a copy so we don't modify the original config data
        new_item = item.copy()
        new_item['power_val'] = clean_power_value(item.get('power', ''))
        processed.append(new_item)
    return processed