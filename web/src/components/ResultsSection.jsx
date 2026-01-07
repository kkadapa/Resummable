import React from 'react';
import { motion } from 'framer-motion';
import { Trophy, Activity, MessageSquare, Repeat } from 'lucide-react';

const ResultsSection = ({ results }) => {
    if (!results) return null;

    return (
        <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.4 }}
            className="space-y-6 h-full flex flex-col"
        >
            <div className="grid grid-cols-3 gap-4">
                {/* Score Card */}
                <div className="bg-surface p-4 rounded-xl border border-white/5 space-y-2">
                    <div className="flex items-center gap-2 text-gray-400">
                        <Trophy className="w-4 h-4 text-yellow-500" />
                        <span className="text-xs uppercase font-bold tracking-wider">Score</span>
                    </div>
                    <p className="text-3xl font-black">{results.score}<span className="text-sm text-gray-500 font-normal">/100</span></p>
                </div>

                {/* Category Card */}
                <div className="bg-surface p-4 rounded-xl border border-white/5 space-y-2">
                    <div className="flex items-center gap-2 text-gray-400">
                        <Activity className="w-4 h-4 text-blue-500" />
                        <span className="text-xs uppercase font-bold tracking-wider">Category</span>
                    </div>
                    <p className="text-xl font-bold truncate">{results.category}</p>
                </div>

                {/* Iterations Card */}
                <div className="bg-surface p-4 rounded-xl border border-white/5 space-y-2">
                    <div className="flex items-center gap-2 text-gray-400">
                        <Repeat className="w-4 h-4 text-green-500" />
                        <span className="text-xs uppercase font-bold tracking-wider">Loops</span>
                    </div>
                    <p className="text-3xl font-black">{results.iteration_count}</p>
                </div>
            </div>

            {/* Reasoning */}
            <div className="bg-surface p-6 rounded-xl border border-white/5 space-y-3">
                <div className="flex items-center gap-2 text-secondary font-semibold">
                    <MessageSquare className="w-5 h-5" />
                    <h3>Analysis & Critique</h3>
                </div>
                <p className="text-gray-300 leading-relaxed text-sm">
                    {results.reasoning}
                </p>
            </div>

            {/* Optimized Content */}
            <div className="flex-1 bg-surface rounded-xl border border-white/5 overflow-hidden flex flex-col">
                <div className="p-4 border-b border-white/5 bg-white/5">
                    <h3 className="font-bold">Optimized Content</h3>
                </div>
                <div className="flex-1 p-4 overflow-auto">
                    <pre className="whitespace-pre-wrap font-mono text-sm text-gray-300 leading-relaxed">
                        {results.refined_resume}
                    </pre>
                </div>
            </div>
        </motion.div>
    );
};

export default ResultsSection;
