from fastapi import FastAPI, UploadFile, File, HTTPException
import uvicorn
import json
import os
import random
from typing import Optional

# Import our logic
from calorie_logic import get_nutrition_info, calculate_tdee
from gemini_coach import generate_nutrition_advice

app = FastAPI(title="NutriVision Backend")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev convenience, or specify ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Model Loading Strategy ---
MODEL_PATH = 'nutrivision_food101_mobilenetv2.h5'
LABELS_PATH = 'food_labels.json'

model = None
food_labels = {}

# Try to load Keras Model
try:
    import tensorflow as tf
    from tensorflow.keras.models import load_model
    from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
    from PIL import Image
    import numpy as np
    import io
    
    # Check if model file exists
    if os.path.exists(MODEL_PATH):
        print(f"Loading model from {MODEL_PATH}...")
        model = load_model(MODEL_PATH)
        print("Model loaded successfully.")
    else:
        print("Model file not found. Using MockModel.")

except ImportError:
    print("TensorFlow not found. Using MockModel.")
except Exception as e:
    print(f"Error loading model: {e}. Using MockModel.")

# Load Labels
if os.path.exists(LABELS_PATH):
    with open(LABELS_PATH, 'r') as f:
        # JSON keys are strings "0", "1", convert to int for valid lookup if needed
        # But our map is "0": "label"
        raw_labels = json.load(f)
        food_labels = {int(k): v for k, v in raw_labels.items()}
else:
    print("Warning: food_labels.json not found.")

def predict_image(image_bytes):
    """
    Returns (label, confidence_score)
    """
    if model:
        # Real Inference
        try:
            image = Image.open(io.BytesIO(image_bytes)).resize((224, 224))
            img_array = np.array(image)
            # Ensure 3 channels
            if img_array.shape[-1] != 3:
                 img_array = np.stack((img_array,)*3, axis=-1)
                 
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array)
            
            preds = model.predict(img_array)
            class_idx = np.argmax(preds[0])
            confidence = float(preds[0][class_idx])
            label = food_labels.get(class_idx, "unknown")
            return label, confidence
        except Exception as e:
            print(f"Inference failed: {e}")
            return "error", 0.0
    else:
        # Mock Inference
        # Pick a random food from our labels for demo purposes
        # Or determinstic based on file size?
        # Let's pick a random one from the top 5 most common foods or just random
        print("Using MOCK INFERENCE")
        mock_label = random.choice(list(food_labels.values()) if food_labels else ["pizza"])
        return mock_label, 0.99

@app.post("/predict_food")
async def predict_food_endpoint(
    file: UploadFile = File(...), 
    user_tdee: int = 2000, 
    current_cals: int = 0,
    goal: str = "maintain"
):
    # 1. Read Image
    contents = await file.read()
    
    # 2. Predict
    label, confidence = predict_image(contents)
    
    if label == "error":
        raise HTTPException(status_code=500, detail="Prediction failed")
        
    # 3. Get Nutrition
    nutrition = get_nutrition_info(label)
    calories = nutrition.get('calories', 0)
    
    # 4. Get Coach Advice
    advice = generate_nutrition_advice(
        user_tdee=user_tdee,
        calories_consumed_so_far=current_cals,
        detected_food_label=label,
        detected_food_calories=calories,
        user_goal=goal
    )
    
    return {
        "success": True,
        "prediction": {
            "label": label,
            "confidence": confidence,
            "nutrition": nutrition
        },
        "coach_advice": advice,
        "backend_mode": "TensorFlow" if model else "Mock"
    }

@app.get("/")
def health_check():
    return {"status": "running", "model_loaded": model is not None}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
