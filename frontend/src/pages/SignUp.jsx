import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';

export default function SignUp() {
  const [role, setRole] = useState('patient');
  const [email, setEmail] = useState('');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    // Simulate successful registration
    navigate('/login');
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1 className="auth-title">Create Account</h1>
        <p className="auth-subtitle">Join MEDINTEL Medical Network</p>

        <div className="role-selector">
          <button
            type="button"
            className={`role-btn ${role === 'doctor' ? 'active doctor' : ''}`}
            onClick={() => { setRole('doctor'); }}
          >
            I'm a Medical Professional
          </button>
          <button
            type="button"
            className={`role-btn ${role === 'patient' ? 'active patient' : ''}`}
            onClick={() => { setRole('patient'); }}
          >
            I'm a Patient
          </button>
        </div>

        <form onSubmit={handleRegister}>
          <div className="form-group">
            <label className="form-label">Full Name</label>
            <input
              type="text"
              className="form-input"
              value={username}
              onChange={e => setUsername(e.target.value)}
              placeholder="e.g. John Doe"
              required
            />
          </div>
          <div className="form-group">
            <label className="form-label">Email Address</label>
            <input
              type="email"
              className="form-input"
              value={email}
              onChange={e => setEmail(e.target.value)}
              placeholder="Enter your email address"
              required
            />
          </div>
          <div className="form-group">
            <label className="form-label">Secure Password</label>
            <input
              type="password"
              className="form-input"
              value={password}
              onChange={e => setPassword(e.target.value)}
              placeholder="••••••••"
              required
            />
          </div>
          <button type="submit" className="btn-primary" style={{ marginTop: '1rem' }}>
            Register Securely
          </button>
        </form>
        <div style={{ textAlign: 'center', marginTop: '2rem', fontSize: '0.95rem' }}>
          <span style={{ color: '#64748b' }}>Already have an account? </span>
          <Link to="/login" style={{ color: role === 'patient' ? '#10b981' : '#2563eb', fontWeight: '600', textDecoration: 'none' }}>
            Sign In Provider
          </Link>
        </div>
      </div>
    </div>
  );
}
