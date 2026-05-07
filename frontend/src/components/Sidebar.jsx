import { Link, useLocation, useNavigate } from 'react-router-dom';
import { LayoutDashboard, HeartPulse, ActivitySquare, TestTube2, Stethoscope, LogOut, User as UserIcon } from 'lucide-react';
import { useEffect, useState } from 'react';

export default function Sidebar() {
  const location = useLocation();
  const navigate = useNavigate();
  const [role, setRole] = useState('doctor');

  useEffect(() => {
    setRole(localStorage.getItem('role') || 'doctor');
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('role');
    localStorage.removeItem('name');
    document.documentElement.removeAttribute('data-theme');
    navigate('/login');
  };

  const menuItems = [
    { path: '/', name: 'Dashboard', icon: <LayoutDashboard size={22} /> },
    { path: '/heart-disease', name: 'Heart Disease', icon: <HeartPulse size={22} /> },
    { path: '/ckd', name: 'Kidney Disease', icon: <ActivitySquare size={22} /> },
    { path: '/liver', name: 'Liver Assessment', icon: <TestTube2 size={22} /> },
    { path: '/anemia', name: 'Anemia Detection', icon: <Stethoscope size={22} /> },
  ];

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <HeartPulse color={role === 'patient' ? '#34d399' : '#38bdf8'} size={28} />
        MEDINTEL
      </div>

      <div style={{ display: 'flex', alignItems: 'center', margin: '2rem 2rem 0', padding: '1rem', background: 'rgba(255,255,255,0.05)', borderRadius: '12px' }}>
        <div style={{ background: role === 'patient' ? '#10b981' : '#3b82f6', color: 'white', padding: '0.6rem', borderRadius: '50%', marginRight: '1rem' }}>
          <UserIcon size={20} />
        </div>
        <div>
          <div style={{ fontSize: '0.8rem', color: '#94a3b8', textTransform: 'uppercase', letterSpacing: '1px' }}>
            {role.toUpperCase()}
          </div>
          <div style={{ fontWeight: '600', color: 'white' }}>
            {role === 'doctor' ? `Dr. ${localStorage.getItem('name') || 'Smith'}` : localStorage.getItem('name') || 'John Doe'}
          </div>
        </div>
      </div>

      <div className="sidebar-nav">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`nav-item ${location.pathname === item.path ? 'active' : ''}`}
          >
            <span className="nav-icon">{item.icon}</span>
            {item.name}
          </Link>
        ))}
      </div>
      <div style={{ padding: '2rem' }}>
        <button
          onClick={handleLogout}
          className="btn-primary"
          style={{
            background: 'transparent',
            border: '1px solid rgba(255,255,255,0.2)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            gap: '10px',
            color: '#e2e8f0',
            boxShadow: 'none'
          }}
        >
          <LogOut size={18} /> Exit Platform
        </button>
      </div>
    </div>
  );
}