import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const api = axios.create({
    baseURL: API_URL,
});

export const predictFood = async (imageFile, userStats) => {
    const formData = new FormData();
    formData.append('file', imageFile);

    // Add query params or form fields? Backend expects query params for tdee etc in the endpoint signature, 
    // but typically they should be in the body. The defined endpoint:
    // async def predict_food_endpoint(file: UploadFile, user_tdee: int, current_cals: int, goal: str)
    // These are query params by default in FastAPI if not typed as Form or Body.
    // Let's pass them as query params.

    return api.post('/predict_food', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
        params: {
            user_tdee: userStats.tdee,
            current_cals: userStats.currentCalories,
            goal: userStats.goal
        }
    });
};
