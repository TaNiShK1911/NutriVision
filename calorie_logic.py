# calorie_logic.py

def calculate_bmr_mifflin_st_jeor(gender, weight_kg, height_cm, age):
    """
    Calculates Basal Metabolic Rate (BMR) using Mifflin-St Jeor Equation.
    
    Formula:
    Men: (10 × weight) + (6.25 × height) - (5 × age) + 5
    Women: (10 × weight) + (6.25 × height) - (5 × age) - 161
    """
    base_calc = (10 * weight_kg) + (6.25 * height_cm) - (5 * age)
    
    if gender.lower() == 'male':
        return base_calc + 5
    elif gender.lower() == 'female':
        return base_calc - 161
    else:
        # Fallback average
        return base_calc - 78 

def calculate_tdee(bmr, activity_level):
    """
    Calculates Total Daily Energy Expenditure (TDEE) based on activity level.
    """
    multipliers = {
        "sedentary": 1.2,      # Little or no exercise
        "lightly_active": 1.375, # Light exercise 1-3 days/week
        "moderately_active": 1.55, # Moderate exercise 3-5 days/week
        "very_active": 1.725,   # Hard exercise 6-7 days/week
        "super_active": 1.9     # Very hard exercise + pysical job
    }
    
    # Normalize input string
    level = activity_level.lower().replace(" ", "_")
    
    # Default to sedentary if not found
    multiplier = multipliers.get(level, 1.2)
    
    return int(bmr * multiplier)

# --- Food-101 Calorie Mapping Strategy ---

# In a real production app, you would likely use a Nutrition API (like Edamam, Nutritionix)
# to look up the 'predicted_label' dynamically. 
# However, for the Food-101 closed set, a static dictionary map is a fast, efficient strategy.

FOOD_101_NUTRITION_MAP = {
    # Label: {Estimated Calories (per 100g or serving), Protein, Carbs, Fat} or just Avg Calories
    "apple_pie": {"calories": 237, "unit": "slice (100g)"},
    "baby_back_ribs": {"calories": 361, "unit": "1/2 rack"},
    "baklava": {"calories": 334, "unit": "piece"},
    "beef_carpaccio": {"calories": 140, "unit": "serving"},
    "beef_tartare": {"calories": 240, "unit": "serving"},
    "beet_salad": {"calories": 120, "unit": "serving"},
    "beignets": {"calories": 220, "unit": "piece"},
    "bibimbap": {"calories": 490, "unit": "bowl"},
    "bread_pudding": {"calories": 270, "unit": "slice"},
    "breakfast_burrito": {"calories": 290, "unit": "burrito"},
    "bruschetta": {"calories": 50, "unit": "piece"},
    "caesar_salad": {"calories": 180, "unit": "serving"},
    "cannoli": {"calories": 200, "unit": "piece"},
    "caprese_salad": {"calories": 220, "unit": "serving"},
    "carrot_cake": {"calories": 350, "unit": "slice"},
    "ceviche": {"calories": 140, "unit": "cup"},
    "cheesecake": {"calories": 321, "unit": "slice"},
    "cheese_plate": {"calories": 450, "unit": "serving"},
    "chicken_curry": {"calories": 340, "unit": "serving"},
    "chicken_quesadilla": {"calories": 520, "unit": "quesadilla"},
    "chicken_wings": {"calories": 203, "unit": "3 wings"},
    "chocolate_cake": {"calories": 371, "unit": "slice"},
    "chocolate_mousse": {"calories": 225, "unit": "cup"},
    "churros": {"calories": 116, "unit": "piece"},
    "clam_chowder": {"calories": 250, "unit": "cup"},
    "club_sandwich": {"calories": 590, "unit": "sandwich"},
    "crab_cakes": {"calories": 160, "unit": "cake"},
    "creme_brulee": {"calories": 280, "unit": "serving"},
    "croque_madame": {"calories": 410, "unit": "sandwich"},
    "cup_cakes": {"calories": 250, "unit": "cupcake"},
    "deviled_eggs": {"calories": 60, "unit": "half egg"},
    "donuts": {"calories": 195, "unit": "donut"},
    "dumplings": {"calories": 40, "unit": "dumpling"},
    "edamame": {"calories": 121, "unit": "cup"},
    "eggs_benedict": {"calories": 600, "unit": "serving"},
    "escargots": {"calories": 80, "unit": "serving"},
    "falafel": {"calories": 57, "unit": "ball"},
    "filet_mignon": {"calories": 320, "unit": "steak"},
    "fish_and_chips": {"calories": 690, "unit": "serving"},
    "foie_gras": {"calories": 460, "unit": "serving"},
    "french_fries": {"calories": 312, "unit": "medium"},
    "french_onion_soup": {"calories": 290, "unit": "bowl"},
    "french_toast": {"calories": 229, "unit": "slice"},
    "fried_calamari": {"calories": 340, "unit": "serving"},
    "fried_rice": {"calories": 330, "unit": "cup"},
    "frozen_yogurt": {"calories": 110, "unit": "cup"},
    "garlic_bread": {"calories": 150, "unit": "slice"},
    "gnocchi": {"calories": 250, "unit": "cup"},
    "greek_salad": {"calories": 210, "unit": "serving"},
    "grilled_cheese_sandwich": {"calories": 390, "unit": "sandwich"},
    "grilled_salmon": {"calories": 350, "unit": "fillet"},
    "guacamole": {"calories": 150, "unit": "serving"},
    "gyoza": {"calories": 50, "unit": "piece"},
    "hamburger": {"calories": 295, "unit": "burger"},
    "hot_and_sour_soup": {"calories": 90, "unit": "bowl"},
    "hot_dog": {"calories": 150, "unit": "dog"},
    "hummus": {"calories": 170, "unit": "3 tbsp"},
    "ice_cream": {"calories": 207, "unit": "scoop"},
    "lasagna": {"calories": 450, "unit": "slice"},
    "lobster_bisque": {"calories": 300, "unit": "cup"},
    "lobster_roll_sandwich": {"calories": 420, "unit": "roll"},
    "macaroni_and_cheese": {"calories": 350, "unit": "cup"},
    "macarons": {"calories": 70, "unit": "cookie"},
    "miso_soup": {"calories": 40, "unit": "bowl"},
    "mussels": {"calories": 175, "unit": "serving"},
    "nachos": {"calories": 450, "unit": "serving"},
    "omelette": {"calories": 154, "unit": "serving"},
    "onion_rings": {"calories": 410, "unit": "medium"},
    "oysters": {"calories": 50, "unit": "6 oysters"},
    "pad_thai": {"calories": 350, "unit": "cup"},
    "paella": {"calories": 350, "unit": "cup"},
    "pancakes": {"calories": 64, "unit": "pancake"},
    "panna_cotta": {"calories": 330, "unit": "serving"},
    "peking_duck": {"calories": 400, "unit": "serving"},
    "pho": {"calories": 350, "unit": "bowl"},
    "pizza": {"calories": 266, "unit": "slice"},
    "pork_chop": {"calories": 290, "unit": "chop"},
    "poutine": {"calories": 510, "unit": "serving"},
    "prime_rib": {"calories": 600, "unit": "slice"},
    "pulled_pork_sandwich": {"calories": 550, "unit": "sandwich"},
    "ramen": {"calories": 436, "unit": "bowl"},
    "ravioli": {"calories": 300, "unit": "serving"},
    "red_velvet_cake": {"calories": 360, "unit": "slice"},
    "risotto": {"calories": 330, "unit": "cup"},
    "samosa": {"calories": 150, "unit": "piece"},
    "sashimi": {"calories": 40, "unit": "piece"},
    "scallops": {"calories": 110, "unit": "serving"},
    "seaweed_salad": {"calories": 106, "unit": "serving"},
    "shrimp_and_grits": {"calories": 450, "unit": "serving"},
    "spaghetti_bolognese": {"calories": 330, "unit": "cup"},
    "spaghetti_carbonara": {"calories": 380, "unit": "cup"},
    "spring_rolls": {"calories": 100, "unit": "roll"},
    "steak": {"calories": 400, "unit": "steak"},
    "strawberry_shortcake": {"calories": 250, "unit": "slice"},
    "sushi": {"calories": 45, "unit": "roll"},
    "tacos": {"calories": 170, "unit": "taco"},
    "takoyaki": {"calories": 40, "unit": "ball"},
    "tiramisu": {"calories": 360, "unit": "slice"},
    "tuna_tartare": {"calories": 160, "unit": "serving"},
    "waffles": {"calories": 82, "unit": "waffle"}
}


def get_nutrition_info(food_label):
    """
    Retrieves nutrition info for a predicted label.
    """
    return FOOD_101_NUTRITION_MAP.get(food_label, {"calories": 250, "unit": "serving (est)"}) # unknown fallback

if __name__ == "__main__":
    # Test Logic
    user_tdee = calculate_tdee(
        calculate_bmr_mifflin_st_jeor('male', 80, 180, 25), 
        'moderately_active'
    )
    print(f"User TDEE: {user_tdee}")
    
    print(f"Pad Thai info: {get_nutrition_info('pad_thai')}")
