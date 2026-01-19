import React, { useState, useRef, useEffect } from 'react';
import { Camera, Upload, CheckCircle, AlertCircle, Loader2 } from 'lucide-react';
import { predictFood } from '../services/api';

export default function FoodScanner() {
    const [image, setImage] = useState(null);
    const [preview, setPreview] = useState(null);
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);
    const fileInputRef = useRef(null);

    const handleFileSelect = (e) => {
        const file = e.target.files[0];
        if (file) {
            setImage(file);
            setPreview(URL.createObjectURL(file));
            setResult(null);
            setError(null);
        }
    };

    const handleScan = async () => {
        if (!image) return;
        setLoading(true);
        setError(null);

        try {
            // Get user stats
            const userStats = JSON.parse(localStorage.getItem('nutrivision_user') || '{"tdee": 2000, "goal": "maintain"}');
            const currentCals = parseInt(localStorage.getItem('nutrivision_today_calories') || '0');

            const response = await predictFood(image, { ...userStats, currentCalories: currentCals });

            if (response.data.success) {
                setResult(response.data);
                // Update local calories
                const foodCals = response.data.prediction.nutrition.calories;
                const newTotal = currentCals + foodCals;
                localStorage.setItem('nutrivision_today_calories', newTotal.toString());

                // Save to history (mock)
                const history = JSON.parse(localStorage.getItem('nutrivision_history') || '[]');
                history.push({
                    item: response.data.prediction.label,
                    calories: foodCals,
                    timestamp: new Date().toISOString()
                });
                localStorage.setItem('nutrivision_history', JSON.stringify(history));
            }
        } catch (err) {
            console.error(err);
            setError("Failed to analyze image. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <h1 className="text-2xl font-bold text-slate-800">Scan Food</h1>

            {/* Upload Area */}
            <div className="card border-dashed border-2 border-slate-200 bg-slate-50 hover:bg-slate-100 transition-colors p-8 flex flex-col items-center justify-center min-h-[300px] cursor-pointer" onClick={() => fileInputRef.current.click()}>
                <input type="file" ref={fileInputRef} className="hidden" accept="image/*" onChange={handleFileSelect} />

                {preview ? (
                    <div className="relative w-full h-full flex flex-col items-center">
                        <img src={preview} alt="Preview" className="max-h-64 rounded-lg shadow-md object-contain" />
                        <button className="mt-4 btn-secondary text-sm z-10" onClick={(e) => { e.stopPropagation(); fileInputRef.current.click() }}>Change Image</button>
                    </div>
                ) : (
                    <>
                        <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center text-primary-600 mb-4">
                            <Camera size={32} />
                        </div>
                        <p className="text-lg font-medium text-slate-700">Tap to Scan or Upload</p>
                        <p className="text-sm text-slate-400 mt-2">Supports JPG, PNG</p>
                    </>
                )}
            </div>

            {image && !result && (
                <button onClick={handleScan} disabled={loading} className="btn-primary w-full flex items-center justify-center gap-2 py-3 text-lg">
                    {loading ? <Loader2 className="animate-spin" /> : <Upload size={20} />}
                    {loading ? 'Analyzing...' : 'Identify Food'}
                </button>
            )}

            {error && (
                <div className="p-4 bg-red-50 text-red-600 rounded-lg flex items-center gap-2">
                    <AlertCircle size={20} />
                    {error}
                </div>
            )}

            {/* Results */}
            {result && (
                <div className="card space-y-4 animate-in zoom-in-95 duration-300">
                    <div className="flex items-start justify-between">
                        <div>
                            <h2 className="text-xl font-bold text-slate-800 capitalize bg-clip-text text-transparent bg-gradient-to-r from-primary-600 to-purple-600">
                                {result.prediction.label.replace(/_/g, ' ')}
                            </h2>
                            <p className="text-sm text-slate-500">Confidence: {(result.prediction.confidence * 100).toFixed(1)}%</p>
                        </div>
                        <div className="text-right">
                            <div className="text-2xl font-bold text-slate-800">{result.prediction.nutrition.calories} <span className="text-sm font-normal text-slate-500">kcal</span></div>
                        </div>
                    </div>

                    <div className="grid grid-cols-3 gap-2 py-2">
                        <div className="bg-orange-50 p-2 rounded text-center">
                            <div className="text-sm text-slate-500">Carbs</div>
                            <div className="font-semibold text-orange-700">{result.prediction.nutrition.carbs}</div>
                        </div>
                        <div className="bg-blue-50 p-2 rounded text-center">
                            <div className="text-sm text-slate-500">Protein</div>
                            <div className="font-semibold text-blue-700">{result.prediction.nutrition.protein}</div>
                        </div>
                        <div className="bg-yellow-50 p-2 rounded text-center">
                            <div className="text-sm text-slate-500">Fat</div>
                            <div className="font-semibold text-yellow-700">{result.prediction.nutrition.fat}</div>
                        </div>
                    </div>

                    {/* Gemini Coach Advice */}
                    {result.coach_advice && (
                        <div className="bg-primary-50 border border-primary-100 rounded-lg p-4 mt-2">
                            <div className="flex items-center gap-2 mb-1 text-primary-700 font-semibold">
                                <CheckCircle size={16} />
                                <span>Coach's Tip</span>
                            </div>
                            <p className="text-slate-700 text-sm leading-relaxed">
                                {result.coach_advice}
                            </p>
                        </div>
                    )}

                    <button onClick={() => window.location.href = '/'} className="btn-secondary w-full">Done</button>
                </div>
            )}
        </div>
    );
}
