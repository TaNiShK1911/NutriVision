import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, User, ScanLine, Utensils } from 'lucide-react';

export default function Layout({ children }) {
    const location = useLocation();

    const isActive = (path) => location.pathname === path;

    return (
        <div className="min-h-screen bg-slate-50 flex flex-col">
            {/* Mobile-first Header/Nav */}
            <nav className="bg-white border-b border-slate-200 sticky top-0 z-10">
                <div className="max-w-4xl mx-auto px-4 h-16 flex items-center justify-between">
                    <div className="flex items-center gap-2">
                        <div className="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center text-white">
                            <Utensils size={18} />
                        </div>
                        <span className="font-bold text-xl text-slate-800 tracking-tight">NutriVision</span>
                    </div>
                </div>
            </nav>

            <main className="flex-1 max-w-4xl mx-auto w-full p-4 pb-24">
                {children}
            </main>

            {/* Bottom Navigation for Mobile */}
            <div className="fixed bottom-0 left-0 right-0 bg-white border-t border-slate-200 safe-area-bottom pb-safe">
                <div className="max-w-4xl mx-auto flex justify-around items-center h-16">
                    <Link to="/" className={`flex flex-col items-center gap-1 w-full h-full justify-center ${isActive('/') ? 'text-primary-600' : 'text-slate-400 hover:text-slate-600'}`}>
                        <LayoutDashboard size={24} />
                        <span className="text-xs font-medium">Daily</span>
                    </Link>

                    <Link to="/scan" className="relative group -mt-8">
                        <div className="w-14 h-14 bg-primary-600 rounded-full shadow-lg shadow-primary-500/30 flex items-center justify-center text-white transform transition-transform group-active:scale-95 border-4 border-slate-50">
                            <ScanLine size={28} />
                        </div>
                    </Link>

                    <Link to="/profile" className={`flex flex-col items-center gap-1 w-full h-full justify-center ${isActive('/profile') ? 'text-primary-600' : 'text-slate-400 hover:text-slate-600'}`}>
                        <User size={24} />
                        <span className="text-xs font-medium">Profile</span>
                    </Link>
                </div>
            </div>
        </div>
    );
}
