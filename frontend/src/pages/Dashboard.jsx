import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { HeartPulse, ActivitySquare, TestTube2, Stethoscope } from 'lucide-react';

export default function Dashboard() {
  const [role, setRole] = useState('doctor');
  const [name, setName] = useState('');

  useEffect(() => {
    setRole(localStorage.getItem('role') || 'doctor');
    const uName = localStorage.getItem('name') || 'Smith';
    // Capitalize first letter
    setName(uName.charAt(0).toUpperCase() + uName.slice(1));
  }, []);

  const tools = [
    { title: 'Heart Disease Analysis', icon: <HeartPulse size={42} color="#ef4444" />, path: '/heart-disease', desc: 'Eval cardiovascular risk logic against latest clinical models.' },
    { title: 'CKD Early Detection', icon: <ActivitySquare size={42} color={role === 'patient' ? '#10b981' : '#3b82f6'} />, path: '/ckd', desc: 'Predict trace risks of Chronic Kidney Disease parameters.' },
    { title: 'Liver Hepatic Assessment', icon: <TestTube2 size={42} color="#eab308" />, path: '/liver', desc: 'Liver function anomaly assessment powered by XGBoost.' },
    { title: 'Anemia Smart Scan', icon: <Stethoscope size={42} color="#8b5cf6" />, path: '/anemia', desc: 'Hemoglobin & Iron profile anomaly identification.' }
  ];

  const greeting = role === 'doctor' ? `Welcome, Dr. ${name}` : `Welcome, ${name}`;
  const subtitle = role === 'doctor'
    ? 'Select a specialized predictive tool to analyze your patient\'s data.'
    : 'Click a module to enter your latest labs and track your health risks privately.';

  return (
    <div style={{ animation: 'fadeInDown 0.4s ease-out' }}>
      <h1 style={{ fontSize: '2.5rem', marginBottom: '0.25rem', letterSpacing: '-0.5px' }}>{greeting}</h1>
      <p style={{ color: '#64748b', marginBottom: '3.5rem', fontSize: '1.1rem' }}>{subtitle}</p>

      <div className="grid-2">
        {tools.map(tool => (
          <Link to={tool.path} key={tool.path} style={{ textDecoration: 'none', color: 'inherit' }}>
            <div className="card" style={{ display: 'flex', alignItems: 'center', cursor: 'pointer', height: '100%', boxSizing: 'border-box' }}>
              <div style={{
                background: role === 'patient' ? 'rgba(16, 185, 129, 0.1)' : 'rgba(59, 130, 246, 0.1)',
                padding: '1.25rem',
                borderRadius: '16px',
                marginRight: '1.75rem',
                display: 'flex',
                transition: 'all 0.3s ease'
              }}>
                {tool.icon}
              </div>
              <div style={{ flex: 1 }}>
                <h3 style={{ margin: '0 0 0.5rem 0', fontSize: '1.35rem', fontWeight: '600' }}>{tool.title}</h3>
                <p style={{ margin: 0, color: '#64748b', lineHeight: '1.5' }}>{tool.desc}</p>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}