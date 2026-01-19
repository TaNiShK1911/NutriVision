from google import genai
import os

# Configure your API key
# Configure your API key
# os.environ["GEMINI_API_KEY"] = "..." # REMOVED FOR SECURITY

def generate_nutrition_advice(user_tdee, calories_consumed_so_far, detected_food_label, detected_food_calories, user_goal="maintain"):
    """
    Uses Google Gemini to generate a short, personalized nutritionist tip.
    """
    
    # Calculate state
    current_total = calories_consumed_so_far + detected_food_calories
    calories_remaining = user_tdee - current_total
    
    system_instruction = (
        "You are NutriVision, a helpful, encouraging, and concise AI Nutritionist. "
        "Your goal is to provide a 1-2 sentence reaction to the user's food choice based on their daily limits. "
        "Do not be judgmental. Be practical. If they have very few calories left, suggest a light dinner. "
        "If they have plenty, encourage them."
    )
    
    user_context = f"""
    User Stats:
    - Daily Calorie Target (TDEE): {user_tdee} kcal
    - Calories Consumed Before This: {calories_consumed_so_far} kcal
    - Just Ate: {detected_food_label} (~{detected_food_calories} kcal)
    - New Total Consumed: {current_total} kcal
    - Calories Remaining: {calories_remaining} kcal
    - Goal: {user_goal} weight
    
    Based on this, give a specific recommendation for the rest of the day. 
    """
    
    full_prompt = system_instruction + "\n\n" + user_context
    
    try:
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite', 
            contents=full_prompt
        )
        return response.text
    except Exception as e:
        print(f"\n\nCRITICAL API ERROR: {e}\n\n")
        return f"NutriVision Coach is offline: {str(e)}"

if __name__ == "__main__":
    # Mock Run
    print("--- Mocking Gemini Response (API Key needed for real run) ---")
    mock_advice = generate_nutrition_advice(
        user_tdee=2500,
        calories_consumed_so_far=1200,
        detected_food_label="hamburger",
        detected_food_calories=500,
        user_goal="lose"
    )
    print(mock_advice)
