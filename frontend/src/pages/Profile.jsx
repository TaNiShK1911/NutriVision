import React, { useState, useEffect } from 'react';
import { Save } from 'lucide-react';

export default function Profile() {
    const [stats, setStats] = useState({
        weight: 70,
        height: 175,
        age: 25,
        gender: 'male',
        activityLevel: '1.2',
        goal: 'maintain',
        tdee: 2000
    });

    useEffect(() => {
        const saved = localStorage.getItem('nutrivision_user');
        if (saved) {
            setStats(JSON.parse(saved));
        }
    }, []);

    const calculateTDEE = (data) => {
        // Mifflin-St Jeor Equation
        let bmr = (10 * data.weight) + (6.25 * data.height) - (5 * data.age);
        bmr += (data.gender === 'male' ? 5 : -161);

        let tdee = Math.round(bmr * parseFloat(data.activityLevel));

        // Adjust for goal
        if (data.goal === 'lose') tdee -= 500;
        if (data.goal === 'gain') tdee += 500;

        return tdee;
    };

    const handleChange = (e) => {
        const { name, value } = e.target;
        setStats(prev => ({ ...prev, [name]: value }));
    };

    const handleSave = () => {
        const tdee = calculateTDEE(stats);
        const newStats = { ...stats, tdee };
        setStats(newStats);
        localStorage.setItem('nutrivision_user', JSON.stringify(newStats));
        alert('Profile saved! TDEE: ' + tdee);
    };

    return (
        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <h1 className="text-2xl font-bold text-slate-800">Your Profile</h1>

            <div className="card space-y-4">
                <div className="grid grid-cols-2 gap-4">
                    <div>
                        <label className="block text-sm font-medium text-slate-700 mb-1">Weight (kg)</label>
                        <input type="number" name="weight" value={stats.weight} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none" />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-slate-700 mb-1">Height (cm)</label>
                        <input type="number" name="height" value={stats.height} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none" />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-slate-700 mb-1">Age</label>
                        <input type="number" name="age" value={stats.age} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none" />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-slate-700 mb-1">Gender</label>
                        <select name="gender" value={stats.gender} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none">
                            <option value="male">Male</option>
                            <option value="female">Female</option>
                        </select>
                    </div>
                </div>

                <div>
                    <label className="block text-sm font-medium text-slate-700 mb-1">Activity Level</label>
                    <select name="activityLevel" value={stats.activityLevel} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none">
                        <option value="1.2">Sedentary (Office job)</option>
                        <option value="1.375">Light Exercise (1-2 days/week)</option>
                        <option value="1.55">Moderate Exercise (3-5 days/week)</option>
                        <option value="1.725">Heavy Exercise (6-7 days/week)</option>
                    </select>
                </div>

                <div>
                    <label className="block text-sm font-medium text-slate-700 mb-1">Goal</label>
                    <select name="goal" value={stats.goal} onChange={handleChange} className="w-full p-2 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none">
                        <option value="lose">Lose Weight (-500 cal)</option>
                        <option value="maintain">Maintain Weight</option>
                        <option value="gain">Gain Muscle (+500 cal)</option>
                    </select>
                </div>

                <div className="pt-4 border-t border-slate-100 mt-4">
                    <div className="flex justify-between items-center mb-4">
                        <span className="text-sm text-slate-500">Daily Target</span>
                        <span className="text-xl font-bold text-primary-600">{stats.tdee} kcal</span>
                    </div>
                    <button onClick={handleSave} className="btn-primary w-full flex items-center justify-center gap-2">
                        <Save size={20} />
                        Save Profile
                    </button>
                </div>
            </div>
        </div>
    );
}
