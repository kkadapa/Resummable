import React from 'react';
import { motion } from 'framer-motion';
import { Bot, Sparkles } from 'lucide-react';

const Header = () => {
    return (
        <motion.header
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="flex items-center justify-between py-6 px-8 border-b border-white/10"
        >
            <div className="flex items-center gap-2">
                <div className="p-2 bg-primary/20 rounded-lg">
                    <Bot className="w-6 h-6 text-primary" />
                </div>
                <h1 className="text-xl font-bold bg-gradient-to-r from-white to-white/50 bg-clip-text text-transparent">
                    Resummable
                </h1>
            </div>
            <div className="flex items-center gap-2 text-sm font-medium text-secondary">
                <Sparkles className="w-4 h-4" />
                <span>AI Powered</span>
            </div>
        </motion.header>
    );
};

export default Header;
