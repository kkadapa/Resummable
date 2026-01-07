import React, { useState } from 'react';
import Header from './components/Header';
import InputSection from './components/InputSection';
import ResultsSection from './components/ResultsSection';
import { analyzeResume } from './api';
import { Toaster, toast } from 'react-hot-toast';

function App() {
  const [isLoading, setIsLoading] = useState(false);
  const [results, setResults] = useState(null);

  const handleAnalyze = async (resumeFile, jdText) => {
    setIsLoading(true);
    setResults(null);
    try {
      const data = await analyzeResume(resumeFile, jdText);
      setResults(data);
      toast.success("Analysis Complete!");
    } catch (error) {
      console.error(error);
      toast.error("Analysis Failed. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-darker text-white font-sans selection:bg-primary/30">
      <Toaster position="bottom-right" toastOptions={{
        style: {
          background: '#1e293b',
          color: '#fff',
          border: '1px solid rgba(255,255,255,0.1)'
        }
      }} />

      <Header />

      <main className="container mx-auto px-6 py-8 h-[calc(100vh-88px)]">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 h-full">
          {/* Left Panel: Input */}
          <div className="h-full flex flex-col justify-center">
            <InputSection onAnalyze={handleAnalyze} isLoading={isLoading} />
          </div>

          {/* Right Panel: Results */}
          <div className="h-full overflow-hidden relative">
            {!results && !isLoading && (
              <div className="absolute inset-0 flex items-center justify-center text-gray-500 opacity-20 pointer-events-none select-none">
                <div className="text-center space-y-4">
                  <div className="w-32 h-32 rounded-full border-4 border-dashed border-current mx-auto animate-[spin_10s_linear_infinite]" />
                  <p className="text-xl font-medium">Waiting for input...</p>
                </div>
              </div>
            )}

            <ResultsSection results={results} />
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
