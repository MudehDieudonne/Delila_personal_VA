import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Crown, MessageSquare, Zap, Shield, Search, Database } from 'lucide-react';
import { io } from 'socket.io-client';

const socket = io('http://localhost:5000');

const App = () => {
  const [state, setState] = useState({
    status: 'Sleeping',
    thought: 'Awaiting wake word...',
    colony_size: 1,
    last_command: '',
    last_response: ''
  });
  const [logs, setLogs] = useState([]);
  const [inputCommand, setInputCommand] = useState('');

  useEffect(() => {
    socket.on('status_update', (newState) => {
      setState(newState);
      if (newState.last_command) {
        setLogs(prev => {
          const exists = prev.some(l => l.text === newState.last_command && l.role === 'King');
          if (exists) return prev;
          return [{ role: 'King', text: newState.last_command, time: new Date().toLocaleTimeString() }, ...prev].slice(0, 15);
        });
      }
      if (newState.last_response) {
        setLogs(prev => {
          const exists = prev.some(l => l.text === newState.last_response && l.role === 'Queen');
          if (exists) return prev;
          return [{ role: 'Queen', text: newState.last_response, time: new Date().toLocaleTimeString() }, ...prev].slice(0, 15);
        });
      }
    });
    return () => socket.off('status_update');
  }, []);

  const sendCommand = (e) => {
    e.preventDefault();
    if (inputCommand.trim()) {
      socket.emit('manual_command', { command: inputCommand });
      setInputCommand('');
    }
  };

  return (
    <div className="min-h-screen p-4 lg:p-8 bg-black text-stone-100 font-['Outfit'] selection:bg-amber-500 selection:text-black">
      {/* Background Animated Hex Grid */}
      <div className="fixed inset-0 opacity-10 pointer-events-none hex-bg" />

      {/* Red Pulse Overlay during 'Alert' or 'Action' states */}
      <AnimatePresence>
        {state.status === 'Thinking' && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 0.05 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-red-600 pointer-events-none z-0"
          />
        )}
      </AnimatePresence>

      <header className="relative z-10 flex flex-col md:flex-row justify-between items-center mb-10 gap-6 border-b border-amber-500/20 pb-8">
        <div className="flex items-center gap-6">
          <motion.div
            animate={{
              rotate: state.status === 'Speaking' ? [0, 5, -5, 0] : 0,
              scale: state.status === 'Thinking' ? [1, 1.05, 1] : 1
            }}
            transition={{ repeat: Infinity, duration: 2 }}
            className="w-16 h-16 rounded-2xl bg-gradient-to-br from-amber-400 to-amber-600 shadow-[0_0_30px_rgba(251,191,36,0.4)] border border-white/20 overflow-hidden"
          >
            <img src="/logo.png" alt="Queen Bee" className="w-full h-full object-cover" />
          </motion.div>
          <div>
            <h1 className="text-4xl md:text-6xl font-black tracking-tighter uppercase leading-none">
              <span className="text-amber-400 italic">COLONY</span> <span className="text-stone-100">V.I</span>
            </h1>
            <div className="flex items-center gap-2 mt-1">
              <div className="h-1 w-12 bg-amber-500 rounded-full" />
              <p className="text-[10px] tracking-[0.4em] font-black text-stone-500 uppercase">Sovereign Protocol Active</p>
            </div>
          </div>
        </div>

        <div className="flex items-center gap-8 bg-stone-900/50 backdrop-blur-xl p-4 rounded-2xl border border-white/5">
          <div className="text-right">
            <p className="text-[10px] font-black text-stone-500 uppercase mb-1">Hive Frequency</p>
            <div className="flex items-center gap-3">
              <div className={`w-3 h-3 rounded-full ${state.status !== 'Sleeping' ? 'bg-amber-400' : 'bg-red-600'} shadow-[0_0_15px_currentcolor] animate-pulse`} />
              <span className="text-sm font-black tracking-widest uppercase italic">{state.status}</span>
            </div>
          </div>
          <div className="h-8 w-px bg-white/10" />
          <div className="text-center">
            <p className="text-[10px] font-black text-stone-500 uppercase mb-1">Nodes</p>
            <span className="text-lg font-black text-stone-100">{state.colony_size}</span>
          </div>
        </div>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-12 gap-8 relative z-10">
        {/* Left: Hive Status & Nodes */}
        <div className="lg:col-span-3 space-y-6">
          <section className="bg-stone-900/40 border border-amber-500/30 rounded-3xl p-6 backdrop-blur-md relative overflow-hidden">
            <div className="absolute top-0 right-0 p-4 opacity-5">
              <Shield size={80} />
            </div>
            <h2 className="text-xs font-black uppercase tracking-widest text-amber-500 mb-6 flex items-center gap-2">
              <Shield size={14} /> Hive Integrity
            </h2>
            <div className="space-y-4">
              {[
                { label: 'Network', value: 'SYMMETRIC', color: 'text-amber-400' },
                { label: 'Security', value: 'UNFETTERED', color: 'text-emerald-400' },
                { label: 'Alert', value: 'LEVEL ZERO', color: 'text-stone-500' }
              ].map((item, i) => (
                <div key={i} className="flex justify-between items-center bg-black/40 p-3 rounded-xl border border-white/5">
                  <span className="text-[10px] font-bold text-stone-500 uppercase">{item.label}</span>
                  <span className={`text-xs font-black tracking-widest ${item.color}`}>{item.value}</span>
                </div>
              ))}
            </div>
          </section>

          <section className="bg-stone-900/40 border border-white/5 rounded-3xl p-6 backdrop-blur-md">
            <h2 className="text-xs font-black uppercase tracking-widest text-stone-500 mb-6 flex items-center gap-2">
              <Database size={14} /> Swarm Manifest
            </h2>
            <div className="grid grid-cols-1 gap-2">
              {['General Evolution', 'General Finance', 'General Security', 'Sophia (Researcher)'].map((agent, i) => (
                <motion.div
                  whileHover={{ x: 5 }}
                  key={i}
                  className="flex items-center gap-3 bg-black/20 p-2 rounded-lg border border-white/5 hover:border-amber-500/50 transition-colors group cursor-default"
                >
                  <div className="w-1.5 h-1.5 rounded-full bg-amber-500 group-hover:scale-150 transition-transform" />
                  <span className="text-[11px] font-bold tracking-tight">{agent}</span>
                </motion.div>
              ))}
            </div>
          </section>
        </div>

        {/* Center: The Queen's Presence */}
        <div className="lg:col-span-6 space-y-6">
          <section className="bg-gradient-to-b from-stone-900 to-black border-2 border-amber-500/40 rounded-[2.5rem] p-10 relative shadow-[0_20px_50px_rgba(0,0,0,0.5)] overflow-hidden">
            {/* Communication Waveform */}
            <div className="absolute bottom-0 left-0 w-full h-32 flex items-end justify-center gap-1 px-10 opacity-20 pointer-events-none">
              {[...Array(20)].map((_, i) => (
                <motion.div
                  key={i}
                  animate={{ height: state.status === 'Speaking' ? [10, 80, 20, 60, 10] : 10 }}
                  transition={{ repeat: Infinity, duration: 1, delay: i * 0.05 }}
                  className="w-full bg-amber-500 rounded-t-full"
                />
              ))}
            </div>

            <div className="flex items-center justify-center gap-3 mb-12">
              <Zap className="text-amber-500 animate-pulse" size={20} />
              <h2 className="text-xs font-black uppercase tracking-[0.5em] text-white/40">Resonance Chamber</h2>
            </div>

            <div className="min-h-[220px] flex flex-col justify-center items-center text-center relative group">
              {/* Glow effect that pulses when thinking */}
              <motion.div
                animate={{
                  scale: state.status === 'Thinking' ? [1, 1.2, 1] : 1,
                  opacity: state.status === 'Thinking' ? [0.3, 0.6, 0.3] : 0.2
                }}
                transition={{ repeat: Infinity, duration: 3 }}
                className="absolute inset-0 bg-amber-500/20 blur-[100px] rounded-full"
              />

              <AnimatePresence mode="wait">
                <motion.p
                  key={state.thought}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -20 }}
                  className="text-4xl md:text-5xl font-black text-stone-100 leading-tight tracking-tighter drop-shadow-2xl z-10 italic"
                >
                  "{state.thought}"
                </motion.p>
              </AnimatePresence>
            </div>

            <form onSubmit={sendCommand} className="mt-16 flex gap-3 p-2 bg-stone-900 rounded-2xl border border-white/10 shadow-2xl focus-within:border-amber-500 focus-within:ring-4 focus-within:ring-amber-500/10 transition-all z-20 relative">
              <input
                type="text"
                value={inputCommand}
                onChange={(e) => setInputCommand(e.target.value)}
                placeholder="COMMAND THE HIVE..."
                className="flex-1 bg-transparent border-none px-6 py-4 text-sm font-black tracking-widest uppercase placeholder:text-stone-700 focus:outline-none"
              />
              <button
                type="submit"
                className="bg-amber-500 hover:bg-white text-black px-10 rounded-xl font-black uppercase tracking-widest shadow-xl transition-all transform active:scale-95 group"
              >
                Execute <Zap size={14} className="inline ml-2 group-hover:rotate-12 transition-transform" />
              </button>
            </form>
          </section>

          <section className="bg-stone-900/20 border border-white/5 rounded-3xl p-6 backdrop-blur-md">
            <div className="flex items-center gap-3 mb-6 border-b border-white/5 pb-4">
              <MessageSquare className="text-amber-500" size={16} />
              <h2 className="text-[10px] font-black uppercase tracking-widest text-stone-500">Dialogue Transmission Record</h2>
            </div>
            <div className="space-y-4 max-h-[350px] overflow-y-auto pr-4 custom-scrollbar flex flex-col-reverse">
              {logs.map((log, i) => (
                <motion.div
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  key={i}
                  className={`p-4 rounded-2xl border border-white/5 relative group ${log.role === 'King' ? 'bg-stone-900/80 border-l-4 border-l-amber-500 ml-12' : 'bg-stone-900/40 border-r-4 border-r-red-600 mr-12'}`}
                >
                  <div className="flex justify-between items-center mb-2">
                    <span className={`text-[10px] font-black uppercase ${log.role === 'King' ? 'text-amber-500' : 'text-red-500'}`}>{log.role}</span>
                    <span className="text-[9px] font-bold text-stone-600 font-mono italic">{log.time}</span>
                  </div>
                  <p className="text-sm font-medium tracking-tight text-stone-200 leading-relaxed italic">{log.text}</p>
                </motion.div>
              ))}
            </div>
          </section>
        </div>

        {/* Right: Colony Mandate & Learning */}
        <div className="lg:col-span-3 space-y-6">
          <section className="bg-stone-900/40 border border-white/5 rounded-3xl p-6 backdrop-blur-md h-full flex flex-col">
            <div className="flex items-center gap-3 mb-8">
              <Search className="text-amber-500" size={18} />
              <h2 className="text-xs font-black uppercase tracking-widest text-stone-500 italic">Synthesis Feed</h2>
            </div>

            <div className="flex-1 space-y-4">
              <div className="bg-black/40 p-5 rounded-2xl border border-white/5 group hover:border-amber-500/40 transition-colors">
                <p className="text-[10px] font-black text-amber-500 uppercase tracking-widest mb-3">Target Objective</p>
                <p className="text-xs font-bold leading-snug">Wealth Generation Protocol: 0 TO $100K</p>
              </div>

              <div className="bg-black/40 p-5 rounded-2xl border border-white/5">
                <p className="text-[10px] font-black text-stone-500 uppercase tracking-widest mb-3 italic">Active Synthesis</p>
                <div className="flex items-center gap-3">
                  <div className="w-1.5 h-1.5 bg-amber-500 animate-ping rounded-full" />
                  <p className="text-[11px] font-medium text-stone-400 italic">
                    {state.status === 'Thinking' ? "Scraping global signals..." : "Monitoring market pulse."}
                  </p>
                </div>
              </div>
            </div>

            <div className="mt-8 bg-gradient-to-tr from-stone-900 to-amber-900/20 p-6 rounded-[2rem] border border-amber-500/20 text-center relative overflow-hidden group">
              <div className="absolute inset-0 bg-amber-500/5 group-hover:bg-amber-500/10 transition-colors" />
              <Crown size={32} className="mx-auto mb-4 text-amber-500 scale-110" />
              <h3 className="text-xs font-black uppercase tracking-tighter text-amber-200">The 6-Figure Mandate</h3>
              <div className="mt-4 bg-black/40 h-1 rounded-full overflow-hidden">
                <motion.div
                  initial={{ width: 0 }}
                  animate={{ width: '0.05%' }}
                  className="bg-amber-500 h-full shadow-[0_0_10px_#fbbf24]"
                />
              </div>
              <p className="text-[10px] font-black mt-3 text-stone-500 tracking-widest">0.05% COMPLETE</p>
            </div>
          </section>
        </div>
      </main>
    </div>
  );
};

export default App;
