'use client';
import { useState } from 'react';

const INTERESTS = ['Anime', 'Movies', 'Cricket', 'Cooking', 'Gaming', 'Memes', 'Internet culture'];
const STYLES = ['Story mode', 'Meme learning', 'Visual diagram explanation', 'Simple explanation', 'Exam focused explanation'];
const GOALS = ['Pass exam', 'Understand concept deeply', 'Interview preparation', 'Quick revision'];

export default function ProfileConfigurator() {
  const [interest, setInterest] = useState('Cricket');
  const [style, setStyle] = useState('Story mode');
  const [goal, setGoal] = useState('Interview preparation');
  const [topic, setTopic] = useState('');
  const [explanation, setExplanation] = useState('');
  const [loading, setLoading] = useState(false);

  // Mock saving preference & fetching explanation
  const handleExplain = async () => {
    setLoading(true);
    // In a real app we'd first save preferences to backend Profile Service
    // POST /api/profile/preferences
    
    // Then call Personalization Service
    // POST /api/learning/explain
    
    setTimeout(() => {
        setExplanation(`[MOCK EXPLANATION FOR ${topic}]\n\nYou requested a ${style} about ${topic}, using analogies from ${interest}, with the goal to ${goal}.\n\nHere is your personalized content!`);
        setLoading(false);
    }, 1000);
  };

  return (
    <div className="max-w-2xl mx-auto p-8 bg-slate-50 rounded-2xl shadow-lg border border-slate-200 font-sans">
      <h2 className="text-2xl font-bold mb-6 text-slate-800 text-center">StudyMemes Persona Configurator</h2>
      
      <div className="space-y-6">
          <div className="bg-white p-5 rounded-xl border border-slate-100 shadow-sm">
            <label className="block text-sm font-semibold text-slate-700 mb-2">1. Analogy Domain (Interest)</label>
            <select 
              className="mt-1 block w-full rounded-lg border-slate-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 p-2.5 bg-slate-50"
              value={interest} 
              onChange={(e) => setInterest(e.target.value)}
            >
              {INTERESTS.map(i => <option key={i} value={i}>{i}</option>)}
            </select>
          </div>

          <div className="bg-white p-5 rounded-xl border border-slate-100 shadow-sm">
            <label className="block text-sm font-semibold text-slate-700 mb-2">2. Learning Style</label>
            <select 
              className="mt-1 block w-full rounded-lg border-slate-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 p-2.5 bg-slate-50"
              value={style} 
              onChange={(e) => setStyle(e.target.value)}
            >
              {STYLES.map(s => <option key={s} value={s}>{s}</option>)}
            </select>
          </div>

          <div className="bg-white p-5 rounded-xl border border-slate-100 shadow-sm">
            <label className="block text-sm font-semibold text-slate-700 mb-2">3. Learning Goal</label>
            <select 
              className="mt-1 block w-full rounded-lg border-slate-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 p-2.5 bg-slate-50"
              value={goal} 
              onChange={(e) => setGoal(e.target.value)}
            >
              {GOALS.map(g => <option key={g} value={g}>{g}</option>)}
            </select>
          </div>
          
          <div className="bg-white p-5 rounded-xl border border-slate-100 shadow-sm">
             <label className="block text-sm font-semibold text-slate-700 mb-2">What do you want to learn?</label>
             <input 
                type="text" 
                placeholder="e.g. Deadlock, Binary Search..." 
                className="mt-1 block w-full rounded-lg border-slate-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 p-2.5 bg-slate-50"
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
             />
          </div>

          <button 
            onClick={handleExplain}
            disabled={!topic || loading}
            className="w-full bg-indigo-600 text-white font-bold py-3 px-4 rounded-xl hover:bg-indigo-700 transition shadow-md disabled:bg-slate-400 disabled:cursor-not-allowed transform active:scale-95"
          >
            {loading ? 'Generating...' : 'Learn Now! ✨'}
          </button>
      </div>
      
      {explanation && (
          <div className="mt-8 p-6 bg-indigo-50 rounded-xl border border-indigo-100">
              <h3 className="text-lg font-bold text-indigo-900 mb-3">AI Response:</h3>
              <p className="text-slate-700 whitespace-pre-wrap">{explanation}</p>
          </div>
      )}
    </div>
  );
}
