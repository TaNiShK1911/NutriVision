import json
from calorie_logic import FOOD_101_NUTRITION_MAP

# Create a simple mapping: 0 -> apple_pie, 1 -> baby_back_ribs...
# Sorted alphabetically to match standard ImageDataGenerator behavior
labels = sorted(list(FOOD_101_NUTRITION_MAP.keys()))
label_map = {i: label for i, label in enumerate(labels)}

with open('food_labels.json', 'w') as f:
    json.dump(label_map, f, indent=4)
    
print("Generated food_labels.json")
