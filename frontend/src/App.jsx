import React, { useState } from 'react';
import axios from 'axios';
import { 
  Upload, 
  FileText, 
  CheckCircle, 
  AlertCircle, 
  Loader2, 
  ShieldCheck, 
  BrainCircuit,
  Briefcase,
  ChevronRight,
  User,
  Mail,
  Phone,
  GraduationCap,
  Sparkles
} from 'lucide-react';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8085/api/v1';

function App() {
  const [file, setFile] = useState(null);
  const [jdText, setJdText] = useState('');
  const [loading, setLoading] = useState(false);
  const [step, setStep] = useState('upload'); // upload, processing, results
  const [mode, setMode] = useState('match'); // match, parse
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.type === 'application/pdf') {
      setFile(selectedFile);
      setError(null);
    } else {
      setError('Please upload a valid PDF file.');
    }
  };

  const handleProcess = async () => {
    if (!file) {
      setError('Please select a CV file.');
      return;
    }
    if (mode === 'match' && !jdText.trim()) {
      setError('Please provide a Job Description for matching.');
      return;
    }

    setLoading(true);
    setStep('processing');
    setError(null);

    const formData = new FormData();
    formData.append(mode === 'match' ? 'cv_file' : 'file', file);
    if (mode === 'match') {
      formData.append('jd_text', jdText);
    }

    try {
      const endpoint = mode === 'match' ? '/jobs/match/pdf' : '/resumes/process';
      const response = await axios.post(`${API_BASE_URL}${endpoint}`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setResults(response.data);
      setStep('results');
    } catch (err) {
      setError(err.response?.data?.detail || 'An error occurred while processing.');
      setStep('upload');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans">
      {/* Header */}
      <nav className="bg-white border-b border-slate-200 px-6 py-4 flex justify-between items-center sticky top-0 z-10">
        <div className="flex items-center gap-2">
          <div className="bg-primary-600 p-2 rounded-lg">
            <BrainCircuit className="text-white w-6 h-6" />
          </div>
          <span className="text-xl font-bold tracking-tight">CV Matcher <span className="text-primary-600">Pro</span></span>
        </div>
        <div className="flex gap-4">
          <button 
            onClick={() => { setMode('match'); setStep('upload'); setResults(null); }}
            className={`px-4 py-2 rounded-full text-sm font-medium transition-all ${mode === 'match' ? 'bg-primary-100 text-primary-700' : 'text-slate-500 hover:bg-slate-100'}`}
          >
            Match JD
          </button>
          <button 
            onClick={() => { setMode('parse'); setStep('upload'); setResults(null); }}
            className={`px-4 py-2 rounded-full text-sm font-medium transition-all ${mode === 'parse' ? 'bg-primary-100 text-primary-700' : 'text-slate-500 hover:bg-slate-100'}`}
          >
            Parse & Redact
          </button>
        </div>
      </nav>

      <main className="max-w-5xl mx-auto p-8">
        {step === 'upload' && (
          <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="text-center space-y-2">
              <h1 className="text-4xl font-extrabold tracking-tight text-slate-900">
                {mode === 'match' ? 'Match your CV to a Job Description' : 'Analyze and Anonymize CVs'}
              </h1>
              <p className="text-slate-500 text-lg">
                {mode === 'match' 
                  ? 'Get AI-powered insights on how well a candidate fits the role.' 
                  : 'Extract structured data and redact personal info automatically.'}
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              {/* File Upload Area */}
              <div className="bg-white p-8 rounded-2xl border-2 border-dashed border-slate-200 hover:border-primary-400 transition-colors flex flex-col items-center justify-center gap-4 group cursor-pointer relative">
                <input 
                  type="file" 
                  accept=".pdf" 
                  onChange={handleFileChange}
                  className="absolute inset-0 opacity-0 cursor-pointer"
                />
                <div className="bg-primary-50 p-4 rounded-full group-hover:scale-110 transition-transform">
                  <Upload className="w-8 h-8 text-primary-600" />
                </div>
                <div className="text-center">
                  <p className="font-semibold text-slate-800">{file ? file.name : 'Click to upload CV (PDF)'}</p>
                  <p className="text-sm text-slate-400">Drag and drop supported</p>
                </div>
              </div>

              {/* JD Input or Info Card */}
              {mode === 'match' ? (
                <div className="bg-white p-6 rounded-2xl border border-slate-200 space-y-3">
                  <label className="text-sm font-bold text-slate-700 flex items-center gap-2">
                    <Briefcase className="w-4 h-4" /> Job Description
                  </label>
                  <textarea 
                    className="w-full h-40 p-4 rounded-xl bg-slate-50 border border-slate-200 focus:ring-2 focus:ring-primary-500 focus:outline-none transition-all resize-none"
                    placeholder="Paste the full job description text here..."
                    value={jdText}
                    onChange={(e) => setJdText(e.target.value)}
                  />
                </div>
              ) : (
                <div className="bg-primary-900 p-8 rounded-2xl text-white space-y-4">
                  <Sparkles className="w-8 h-8 text-primary-400" />
                  <h3 className="text-xl font-bold">Intelligent Parsing</h3>
                  <ul className="space-y-3 text-primary-100/80">
                    <li className="flex items-center gap-2"><CheckCircle className="w-4 h-4 text-primary-400" /> Extracts name, email, and skills.</li>
                    <li className="flex items-center gap-2"><CheckCircle className="w-4 h-4 text-primary-400" /> Calculates years of experience.</li>
                    <li className="flex items-center gap-2"><CheckCircle className="w-4 h-4 text-primary-400" /> Redacts contact info for privacy.</li>
                  </ul>
                </div>
              )}
            </div>

            {error && (
              <div className="bg-red-50 text-red-700 p-4 rounded-xl flex items-center gap-3 border border-red-100">
                <AlertCircle className="w-5 h-5 shrink-0" />
                <p className="font-medium">{error}</p>
              </div>
            )}

            <button 
              onClick={handleProcess}
              disabled={loading}
              className="w-full bg-primary-600 hover:bg-primary-700 text-white font-bold py-4 rounded-2xl shadow-lg shadow-primary-200 transition-all transform hover:-translate-y-1 active:scale-95 disabled:opacity-50 disabled:translate-y-0"
            >
              {loading ? (
                <span className="flex items-center justify-center gap-2">
                  <Loader2 className="animate-spin" /> Processing...
                </span>
              ) : (
                mode === 'match' ? 'Calculate Match' : 'Process CV'
              )}
            </button>
          </div>
        )}

        {step === 'processing' && (
          <div className="flex flex-col items-center justify-center py-20 space-y-6 animate-pulse">
            <div className="relative">
              <BrainCircuit className="w-24 h-24 text-primary-600" />
              <div className="absolute inset-0 bg-primary-600 blur-3xl opacity-20 -z-10 animate-pulse"></div>
            </div>
            <div className="text-center">
              <h2 className="text-2xl font-bold text-slate-800">AI at work...</h2>
              <p className="text-slate-500">Extracting data and analyzing semantic patterns.</p>
            </div>
          </div>
        )}

        {step === 'results' && results && (
          <div className="space-y-8 animate-in fade-in zoom-in-95 duration-500">
            <div className="flex items-center justify-between">
              <h2 className="text-3xl font-extrabold text-slate-900 flex items-center gap-3">
                <ShieldCheck className="text-green-500 w-8 h-8" /> Analysis Ready
              </h2>
              <button 
                onClick={() => setStep('upload')}
                className="text-primary-600 font-semibold hover:underline"
              >
                ← Start New
              </button>
            </div>

            {mode === 'match' ? (
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {/* Score Card */}
                <div className="md:col-span-1 bg-white p-8 rounded-3xl border border-slate-200 flex flex-col items-center justify-center text-center space-y-4">
                  <div className="relative w-32 h-32 flex items-center justify-center">
                    <svg className="w-full h-full transform -rotate-90">
                      <circle cx="64" cy="64" r="58" stroke="currentColor" strokeWidth="8" fill="transparent" className="text-slate-100" />
                      <circle cx="64" cy="64" r="58" stroke="currentColor" strokeWidth="8" fill="transparent" strokeDasharray={364} strokeDashoffset={364 - (364 * results.score / 100)} className="text-primary-600 transition-all duration-1000" />
                    </svg>
                    <span className="absolute text-3xl font-black">{results.score}%</span>
                  </div>
                  <p className="font-bold text-lg text-slate-800">Match Score</p>
                  <p className="text-sm text-slate-500 leading-relaxed italic">"{results.explanation}"</p>
                </div>

                {/* Skills columns */}
                <div className="md:col-span-2 space-y-6">
                  <div className="bg-white p-6 rounded-3xl border border-slate-200">
                    <h3 className="text-sm font-black text-slate-400 uppercase tracking-widest mb-4">Matching Skills</h3>
                    <div className="flex flex-wrap gap-2">
                       {results.matching_skills.map(skill => (
                         <span key={skill} className="bg-green-50 text-green-700 px-3 py-1 rounded-full text-sm font-bold flex items-center gap-1">
                           <CheckCircle className="w-3 h-3" /> {skill}
                         </span>
                       ))}
                    </div>
                  </div>
                  <div className="bg-white p-6 rounded-3xl border border-slate-200">
                    <h3 className="text-sm font-black text-slate-400 uppercase tracking-widest mb-4">Missing Skills</h3>
                    <div className="flex flex-wrap gap-2">
                       {results.missing_skills.map(skill => (
                         <span key={skill} className="bg-red-50 text-red-700 px-3 py-1 rounded-full text-sm font-bold flex items-center gap-1">
                           <AlertCircle className="w-3 h-3" /> {skill}
                         </span>
                       ))}
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                {/* Profile Summary */}
                <div className="bg-white p-8 rounded-3xl border border-slate-200 space-y-6">
                  <div className="flex flex-col items-center border-b border-slate-100 pb-6">
                    <div className="bg-slate-100 p-4 rounded-full mb-3">
                      <User className="w-10 h-10 text-slate-600" />
                    </div>
                    <h3 className="text-xl font-bold">{results.extracted_info.name || 'Unknown Candidate'}</h3>
                    <p className="text-primary-600 font-semibold">{results.extracted_info.experience_years} Years Experience</p>
                  </div>
                  
                  <div className="space-y-4">
                    <div className="flex items-center gap-3">
                      <Mail className="w-5 h-5 text-slate-400" />
                      <span className="text-slate-600 truncate">{results.extracted_info.email || 'N/A'}</span>
                    </div>
                    <div className="flex items-center gap-3">
                      <Phone className="w-5 h-5 text-slate-400" />
                      <span className="text-slate-600">{results.extracted_info.phone || 'N/A'}</span>
                    </div>
                    <div className="space-y-2 pt-2">
                      <label className="text-[10px] font-black text-slate-400 uppercase tracking-widest flex items-center gap-1">
                        <GraduationCap className="w-3 h-3" /> Education
                      </label>
                      <ul className="text-sm text-slate-600 list-disc pl-4">
                        {results.extracted_info.education.map((edu, i) => <li key={i}>{edu}</li>)}
                      </ul>
                    </div>
                  </div>
                </div>

                {/* Redacted Preview */}
                <div className="md:col-span-2 bg-slate-900 rounded-3xl p-8 relative overflow-hidden shadow-2xl">
                  <div className="absolute top-0 right-0 p-4">
                    <span className="bg-primary-500/20 text-primary-300 text-[10px] font-black uppercase tracking-widest px-2 py-1 rounded backdrop-blur-md border border-primary-500/20">Redacted Preview</span>
                  </div>
                  <div className="max-h-[500px] overflow-y-auto pr-4 custom-scrollbar text-slate-400 text-sm leading-relaxed font-mono whitespace-pre-wrap">
                    {results.redacted_text}
                  </div>
                </div>
              </div>
            )}
          </div>
        )}
      </main>
      
      <footer className="mt-auto py-8 text-center text-slate-400 text-xs font-medium">
        Built with FastAPI & Gen AI • CV Matcher Pro © 2026
      </footer>
    </div>
  );
}

export default App;
