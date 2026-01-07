import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Upload, FileText, ArrowRight } from 'lucide-react';
import { cn } from '../lib/utils';

const InputSection = ({ onAnalyze, isLoading }) => {
    const [resume, setResume] = useState(null);
    const [jdText, setJdText] = useState('');

    const handleFileChange = (e) => {
        if (e.target.files && e.target.files[0]) {
            setResume(e.target.files[0]);
        }
    };

    const handleSubmit = () => {
        if (resume && jdText) {
            onAnalyze(resume, jdText);
        }
    };

    return (
        <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="space-y-6"
        >
            <div className="space-y-2">
                <h2 className="text-2xl font-bold">Upload Materials</h2>
                <p className="text-gray-400">Upload your resume and the job description to get started.</p>
            </div>

            {/* Resume Upload */}
            <div className="group relative">
                <input
                    type="file"
                    accept=".pdf"
                    onChange={handleFileChange}
                    className="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-10"
                />
                <div className={cn(
                    "border-2 border-dashed border-white/10 rounded-xl p-8 transition-all duration-300",
                    "group-hover:border-primary/50 group-hover:bg-primary/5",
                    resume ? "border-green-500/50 bg-green-500/5" : ""
                )}>
                    <div className="flex flex-col items-center gap-4 text-center">
                        <div className={cn(
                            "p-4 rounded-full bg-surface transition-colors",
                            resume ? "text-green-400" : "text-primary"
                        )}>
                            {resume ? <FileText className="w-8 h-8" /> : <Upload className="w-8 h-8" />}
                        </div>
                        <div>
                            <p className="font-semibold text-lg">{resume ? resume.name : "Drop your resume PDF here"}</p>
                            <p className="text-sm text-gray-500 mt-1">or click to browse</p>
                        </div>
                    </div>
                </div>
            </div>

            {/* JD Text Area */}
            <div className="space-y-2">
                <label className="text-sm font-medium text-gray-300">Job Description</label>
                <textarea
                    value={jdText}
                    onChange={(e) => setJdText(e.target.value)}
                    placeholder="Paste the job description here..."
                    className="w-full h-48 bg-surface border border-white/10 rounded-xl p-4 focus:ring-2 focus:ring-primary/50 focus:border-transparent outline-none transition-all resize-none"
                />
            </div>

            <button
                onClick={handleSubmit}
                disabled={!resume || !jdText || isLoading}
                className={cn(
                    "w-full py-4 rounded-xl font-bold text-lg flex items-center justify-center gap-2 transition-all",
                    "bg-gradient-to-r from-primary to-secondary hover:opacity-90",
                    "disabled:opacity-50 disabled:cursor-not-allowed"
                )}
            >
                {isLoading ? (
                    <span className="animate-pulse">Analyzing...</span>
                ) : (
                    <>
                        Optimize Resume <ArrowRight className="w-5 h-5" />
                    </>
                )}
            </button>

        </motion.div>
    );
};

export default InputSection;
