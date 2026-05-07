import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';

export default function Login() {
  const [role, setRole] = useState('doctor'); // 'doctor' or 'patient'
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      // Temporary mocked behavior securely setting roles
      localStorage.setItem('token', 'fake-jwt-token-for-now');
      localStorage.setItem('role', role);
      localStorage.setItem('name', email.split('@')[0]);
      
      // Update theme
      document.documentElement.setAttribute('data-theme', role);
      navigate('/');
    } catch (err) {
      setError('Invalid credentials');
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1 className="auth-title">MEDINTEL</h1>
        <p className="auth-subtitle">AI Healthcare Decision Support</p>

        <div className="role-selector">
          <button 
            type="button" 
            className={`role-btn ${role === 'doctor' ? 'active doctor' : ''}`}
            onClick={() => { setRole('doctor'); setEmail('doctor@medintel.com'); }}
          >
            I am a Doctor
          </button>
          <button 
            type="button" 
            className={`role-btn ${role === 'patient' ? 'active patient' : ''}`}
            onClick={() => { setRole('patient'); setEmail('john.doe@email.com'); }}
          >
            I am a Patient
          </button>
        </div>
        
        {error && <div style={{ color: 'red', marginBottom: '1rem', textAlign: 'center', fontWeight: '500' }}>{error}</div>}
        
        <form onSubmit={handleLogin}>
          <div className="form-group">
            <label className="form-label">Email Address</label>
            <input 
              type="email" 
              className="form-input" 
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Enter your email"
              required 
            />
          </div>
          <div className="form-group">
            <label className="form-label">Password</label>
            <input 
              type="password" 
              className="form-input" 
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              required 
            />
          </div>
          <button type="submit" className="btn-primary" style={{marginTop: '1rem'}}>
            Secure Sign In
          </button>
        </form>

        <div style={{textAlign: 'center', marginTop: '2rem', fontSize: '0.95rem'}}>
          <span style={{color: '#64748b'}}>New to MEDINTEL? </span>
          <Link to="/signup" style={{color: role === 'patient' ? '#10b981' : '#2563eb', fontWeight: '600', textDecoration: 'none'}}>
            Create an account
          </Link>
        </div>
      </div>
    </div>
  );
}