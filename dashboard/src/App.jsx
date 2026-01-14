import React, { useState, useEffect } from 'react';
import {
    LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend,
    AreaChart, Area, BarChart, Bar, Cell, PieChart, Pie, ScatterChart, Scatter
} from 'recharts';
import {
    Database, Search, Filter, Download,
    ChevronDown, HelpCircle, User, Layout
} from 'lucide-react';

const Dashboard = () => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch('/data/dashboard_data.json')
            .then(res => res.json())
            .then(json => {
                setData(json);
                setLoading(false);
            })
            .catch(err => {
                console.error("Error loading data:", err);
                setLoading(false);
            });
    }, []);

    if (loading) return (
        <div className="flex items-center justify-center min-h-screen bg-[#f3f2f1]">
            <div className="text-sm font-semibold text-slate-600 animate-pulse uppercase tracking-[2px]">Loading Report...</div>
        </div>
    );

    if (!data) return (
        <div className="flex flex-col items-center justify-center min-h-screen bg-[#f3f2f1] text-[#252423]">
            <div className="pbi-card p-12 text-center max-w-lg">
                <h2 className="text-xl font-bold mb-4">No data available</h2>
                <p className="text-sm text-slate-500 mb-8">The reporting engine could not locate the source JSON. Please verify the ETL pipeline output.</p>
                <button onClick={() => window.location.reload()} className="px-6 py-2 bg-[#0078d4] text-white font-bold text-sm">RETRY</button>
            </div>
        </div>
    );

    // Colores profesionales de Power BI
    const COLORS = ['#0078d4', '#107c10', '#a80000', '#5c2d91', '#008272', '#001066'];

    return (
        <div className="min-h-screen flex flex-col bg-[#f3f2f1]">
            <header className="bg-[#111] text-white px-5 py-2 flex items-center justify-between text-xs font-semibold">
                <div className="flex items-center gap-6">
                    <div className="flex items-center gap-2">
                        <Layout size={14} className="text-[#0078d4]" />
                        <span className="uppercase tracking-tighter text-sm">MULTISYSTEM COMPANY</span>
                    </div>
                    <div className="h-4 w-px bg-white/20 mx-1"></div>
                    <span className="text-slate-400">DASHBOARD</span>
                </div>
                <div className="flex items-center gap-4">
                    <HelpCircle size={14} className="cursor-pointer hover:text-white" />
                    <SettingsIcon size={14} className="cursor-pointer hover:text-white" />
                    <div className="h-6 w-6 rounded-full bg-blue-600 flex items-center justify-center text-[10px] cursor-pointer">AD</div>
                </div>
            </header>

            {/* Ribbon Bar */}
            <div className="bg-white border-b border-[#e1dfdd] px-6 py-1 flex items-center gap-6 text-[11px] font-medium text-[#323130]">
                {['File', 'Home', 'Insert', 'Modeling', 'View', 'Optimize'].map((item) => (
                    <span
                        key={item}
                        className={`py-1 cursor-pointer transition-colors ${item === 'Home' ? 'border-b-2 border-[#0078d4]' : 'hover:bg-slate-50'}`}
                        onClick={() => alert(`Functionality for '${item}' will be available in the Enterprise version.`)}
                    >
                        {item}
                    </span>
                ))}
                <div className="flex-1"></div>
                <div className="flex items-center gap-2 px-3 py-1 bg-slate-100 rounded cursor-pointer hover:bg-slate-200" onClick={() => window.print()}>
                    <Download size={12} />
                    <span>Export</span>
                    <ChevronDown size={10} />
                </div>
            </div>

            {/* Main Content */}
            <div className="flex-1 flex overflow-hidden">
                {/* Left Filters - Hidden for density if needed, or sidebar */}

                {/* Report Canvas */}
                <main className="flex-1 overflow-y-auto p-4 sm:p-6 lg:p-8">
                    {/* Analysis Title and Search */}
                    <div className="mb-6">
                        <h1 className="text-[#107c10] text-3xl font-light mb-4">Sales Analytics</h1>
                        <div className="relative max-w-md">
                            <input
                                type="text"
                                placeholder="Ask a question about your data"
                                className="w-full border border-[#e1dfdd] px-4 py-2 text-sm focus:outline-none focus:border-[#0078d4]"
                            />
                        </div>
                    </div>

                    {/* GRID OF CARDS - High Density Layout */}
                    <div className="grid grid-cols-12 gap-4">

                        {/* Main Bar Chart - Regional Lead style */}
                        <div className="col-span-12 lg:col-span-6 pbi-card h-[400px] flex flex-col">
                            <div className="pbi-card-header">Revenue Trend by Date</div>
                            <div className="flex-1 p-4">
                                <ResponsiveContainer width="100%" height="100%">
                                    <BarChart data={data.daily_trends}>
                                        <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f3f2f1" />
                                        <XAxis dataKey="date" axisLine={{ stroke: '#e1dfdd' }} tickLine={false} tick={{ fontSize: 10, fill: '#605e5c' }} />
                                        <YAxis axisLine={{ stroke: '#e1dfdd' }} tickLine={false} tick={{ fontSize: 10, fill: '#605e5c' }} />
                                        <Tooltip cursor={{ fill: 'rgba(0,0,0,0.05)' }} />
                                        <Bar dataKey="revenue" fill="#0078d4" barSize={30} />
                                    </BarChart>
                                </ResponsiveContainer>
                            </div>
                        </div>

                        {/* Sales Distribution Chart - Pie/Donut */}
                        <div className="col-span-12 lg:col-span-3 pbi-card h-[400px] flex flex-col">
                            <div className="pbi-card-header">Product Sales Share</div>
                            <div className="flex-1 p-4">
                                <ResponsiveContainer width="100%" height="100%">
                                    <PieChart>
                                        <Pie
                                            data={data.product_performance.slice(0, 5)}
                                            cx="50%"
                                            cy="50%"
                                            innerRadius={50}
                                            outerRadius={80}
                                            dataKey="revenue"
                                            nameKey="name"
                                            stroke="#fff"
                                            strokeWidth={2}
                                        >
                                            {data.product_performance.slice(0, 5).map((entry, index) => (
                                                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                            ))}
                                        </Pie>
                                        <Tooltip />
                                        <Legend iconType="square" align="bottom" wrapperStyle={{ fontSize: '10px' }} />
                                    </PieChart>
                                </ResponsiveContainer>
                            </div>
                        </div>

                        {/* Top Product List Style Bar Chart */}
                        <div className="col-span-12 lg:col-span-3 pbi-card h-[400px] flex flex-col">
                            <div className="pbi-card-header">Top Products Comparison</div>
                            <div className="flex-1 p-4">
                                <ResponsiveContainer width="100%" height="100%">
                                    <BarChart data={data.product_performance.slice(0, 6)} layout="vertical">
                                        <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="#f3f2f1" />
                                        <XAxis type="number" hide />
                                        <YAxis dataKey="name" type="category" width={80} axisLine={false} tickLine={false} tick={{ fontSize: 10, fill: '#323130' }} />
                                        <Tooltip cursor={{ fill: 'rgba(0,0,0,0.02)' }} />
                                        <Bar dataKey="revenue" fill="#107c10" barSize={20} />
                                    </BarChart>
                                </ResponsiveContainer>
                            </div>
                        </div>

                        {/* LINE CHART - Average over time */}
                        <div className="col-span-12 lg:col-span-4 pbi-card h-[250px] flex flex-col">
                            <div className="pbi-card-header">Order Frequency Trend</div>
                            <div className="flex-1 p-4">
                                <ResponsiveContainer width="100%" height="100%">
                                    <LineChart data={data.daily_trends}>
                                        <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f3f2f1" />
                                        <XAxis dataKey="date" hide />
                                        <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 9 }} />
                                        <Tooltip />
                                        <Line type="monotone" dataKey="orders" stroke="#5c2d91" strokeWidth={2} dot={false} />
                                    </LineChart>
                                </ResponsiveContainer>
                            </div>
                        </div>

                        {/* SCATTER CLOUD STYLE (Placeholder simulation of high density) */}
                        <div className="col-span-12 lg:col-span-4 pbi-card h-[250px] flex flex-col">
                            <div className="pbi-card-header">Product Revenue Dispersion</div>
                            <div className="flex-1 p-4 flex items-center justify-center text-center">
                                <div className="text-[48px] font-bold text-slate-800 leading-none">
                                    {data.summary.total_items}
                                    <div className="text-sm font-normal text-slate-500 uppercase tracking-widest mt-2">Total Units Sold</div>
                                </div>
                            </div>
                        </div>

                        {/* KPI Summary Cards */}
                        <div className="col-span-12 lg:col-span-4 grid grid-cols-2 gap-4 h-[250px]">
                            <div className="pbi-card p-4 flex flex-col justify-center">
                                <div className="text-[#a80000] text-2xl font-bold leading-none">${(data.summary.total_revenue / 1000).toFixed(1)}M</div>
                                <div className="text-[10px] uppercase font-bold text-slate-500 mt-2">Variance to Budget</div>
                            </div>
                            <div className="pbi-card p-4 flex flex-col justify-center">
                                <div className="text-[#0078d4] text-2xl font-bold leading-none">${data.summary.avg_ticket.toFixed(2)}</div>
                                <div className="text-[10px] uppercase font-bold text-slate-500 mt-2">Average Cost Per Trip</div>
                            </div>
                            <div className="pbi-card p-4 flex flex-col justify-center col-span-2">
                                <div className="text-[#107c10] text-3xl font-bold leading-none">{data.summary.total_orders}</div>
                                <div className="text-[10px] uppercase font-bold text-slate-500 mt-2">Successfully Processed Orders</div>
                            </div>
                        </div>

                    </div>
                </main>
            </div>

            {/* Page Tabs Footer - Power BI style */}
            <footer className="bg-white border-t border-[#e1dfdd] px-6 py-1 flex items-center gap-4 text-xs font-medium">
                <div className="bg-[#0078d4] text-white px-3 py-1 -mt-1 h-8 flex items-center border-t-2 border-[#0078d4] cursor-pointer">Overview</div>
                <div className="text-[#323130] px-3 py-1 cursor-pointer hover:bg-slate-50" onClick={() => alert('Trend Analysis view is being compiled...')}>Trend Analysis</div>
                <div className="text-[#323130] px-3 py-1 cursor-pointer hover:bg-slate-50" onClick={() => alert('Product Details view is restricted for your role.')}>Product Details</div>
                <div className="flex-1"></div>
                <div className="text-slate-400 text-[10px]">Page 1 of 1</div>
            </footer>
        </div>
    );
};

// Placeholder for Power BI icons
const SettingsIcon = ({ size }) => (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.1a2 2 0 0 1-1-1.72v-.51a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"></path>
        <circle cx="12" cy="12" r="3"></circle>
    </svg>
);

export default Dashboard;
