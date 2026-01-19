import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Plus, TrendingUp, Flame } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts';

export default function Dashboard() {
    const [todayCals, setTodayCals] = useState(0);
    const [tdee, setTdee] = useState(2000);
    const [history, setHistory] = useState([]);

    useEffect(() => {
        const storedCals = localStorage.getItem('nutrivision_today_calories');
        if (storedCals) setTodayCals(parseInt(storedCals));

        const user = localStorage.getItem('nutrivision_user');
        if (user) setTdee(JSON.parse(user).tdee);

        const storedHistory = localStorage.getItem('nutrivision_history');
        if (storedHistory) setHistory(JSON.parse(storedHistory));
    }, []);

    const progress = Math.min((todayCals / tdee) * 100, 100);

    // Mock data for weekly chart
    const weeklyData = [
        { day: 'Mon', cals: 1800 },
        { day: 'Tue', cals: 2100 },
        { day: 'Wed', cals: 1950 },
        { day: 'Thu', cals: 2300 },
        { day: 'Fri', cals: 1700 }, // Mock
        { day: 'Today', cals: todayCals },
    ];

    return (
        <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <header className="flex justify-between items-center">
                <div>
                    <h1 className="text-2xl font-bold text-slate-800">Hello, User</h1>
                    <p className="text-slate-500 text-sm">Let's hit your goals today!</p>
                </div>
                <Link to="/scan" className="bg-primary-600 w-10 h-10 rounded-full flex items-center justify-center text-white shadow-lg shadow-primary-500/30 hover:bg-primary-700 transition">
                    <Plus size={24} />
                </Link>
            </header>

            {/* Daily Progress Card */}
            <div className="card bg-gradient-to-br from-primary-900 to-primary-700 text-white border-none shadow-xl shadow-primary-500/20">
                <div className="flex justify-between items-start mb-4">
                    <div className="flex items-center gap-2">
                        <Flame className="text-orange-400 fill-orange-400" size={20} />
                        <span className="font-semibold text-primary-100">Calories Today</span>
                    </div>
                    <span className="text-xs bg-primary-800 px-2 py-1 rounded-full text-primary-200">Goal: {tdee}</span>
                </div>

                <div className="flex items-end gap-1 mb-2">
                    <span className="text-4xl font-bold tracking-tight">{todayCals}</span>
                    <span className="text-primary-300 font-medium mb-1">kcal</span>
                </div>

                <div className="w-full bg-primary-950/30 h-3 rounded-full overflow-hidden">
                    <div
                        className="bg-white h-full rounded-full transition-all duration-1000 ease-out"
                        style={{ width: `${progress}%` }}
                    />
                </div>
                <div className="mt-2 text-right text-xs text-primary-200">
                    {Math.max(tdee - todayCals, 0)} kcal remaining
                </div>
            </div>

            {/* Weekly Trend */}
            <div className="card">
                <div className="flex items-center gap-2 mb-6">
                    <TrendingUp className="text-primary-600" size={20} />
                    <h2 className="font-bold text-slate-800">Weekly Trend</h2>
                </div>
                <div className="h-48 w-full">
                    <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={weeklyData}>
                            <XAxis dataKey="day" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#94a3b8' }} />
                            <Tooltip
                                contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                                cursor={{ fill: '#f1f5f9' }}
                            />
                            <Bar dataKey="cals" radius={[4, 4, 0, 0]}>
                                {weeklyData.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={entry.day === 'Today' ? '#7c3aed' : '#cbd5e1'} />
                                ))}
                            </Bar>
                        </BarChart>
                    </ResponsiveContainer>
                </div>
            </div>

            {/* Recent Log Mock */}
            <div>
                <h3 className="font-bold text-slate-800 mb-2">Recent Logs</h3>
                {history.length === 0 ? (
                    <div className="text-center py-8 text-slate-400 text-sm">No food logged yet.</div>
                ) : (
                    <div className="space-y-2">
                        {history.slice().reverse().slice(0, 5).map((item, i) => (
                            <div key={i} className="bg-white p-3 rounded-lg border border-slate-100 flex justify-between items-center shadow-sm">
                                <span className="capitalize font-medium text-slate-700">{item.item.replace(/_/g, ' ')}</span>
                                <span className="text-sm font-semibold text-slate-600">{item.calories} kcal</span>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
}
