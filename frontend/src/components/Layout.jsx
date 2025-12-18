import { Link, Outlet } from 'react-router-dom';
import { Image, Users, Calendar, Settings } from 'lucide-react';

export default function Layout() {
    return (
        <div className="flex h-screen bg-gray-50">
            {/* Sidebar */}
            <aside className="w-64 bg-white border-r border-gray-200 hidden md:flex flex-col">
                <div className="p-6">
                    <h1 className="text-2xl font-bold text-blue-600 flex items-center gap-2">
                        <Image className="w-8 h-8" />
                        Photos
                    </h1>
                </div>

                <nav className="flex-1 px-4 space-y-2">
                    <Link to="/" className="flex items-center gap-3 px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 rounded-lg transition-colors">
                        <Image className="w-5 h-5" />
                        <span className="font-medium">Timeline</span>
                    </Link>
                    <Link to="/people" className="flex items-center gap-3 px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 rounded-lg transition-colors">
                        <Users className="w-5 h-5" />
                        <span className="font-medium">People</span>
                    </Link>
                    <Link to="/moments" className="flex items-center gap-3 px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 rounded-lg transition-colors">
                        <Calendar className="w-5 h-5" />
                        <span className="font-medium">Moments</span>
                    </Link>
                </nav>

                <div className="p-4 border-t border-gray-200">
                    <button className="flex items-center gap-3 px-4 py-3 text-gray-700 hover:bg-gray-100 rounded-lg w-full transition-colors">
                        <Settings className="w-5 h-5" />
                        <span className="font-medium">Settings</span>
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 overflow-y-auto">
                <div className="p-8">
                    <Outlet />
                </div>
            </main>
        </div>
    );
}
