import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Login from './pages/Login.jsx';
import SignUp from './pages/SignUp.jsx';
import Dashboard from './pages/Dashboard.jsx';
import Sidebar from './components/Sidebar.jsx';
import HeartDisease from './pages/HeartDisease.jsx';
import CKD from './pages/CKD.jsx';
import Liver from './pages/Liver.jsx';
import Anemia from './pages/Anemia.jsx';
import { useEffect } from 'react';

function ProtectedRoute({ children }) {
  const token = localStorage.getItem('token');

  useEffect(() => {
    const role = localStorage.getItem('role') || 'doctor';
    document.documentElement.setAttribute('data-theme', role);
  }, []);

  if (!token) return <Navigate to="/login" />;

  return (
    <div className="dashboard-layout">
      <Sidebar />
      <div className="main-content">
        {children}
      </div>
    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<SignUp />} />
        <Route path="/" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
        <Route path="/heart-disease" element={<ProtectedRoute><HeartDisease /></ProtectedRoute>} />
        <Route path="/ckd" element={<ProtectedRoute><CKD /></ProtectedRoute>} />
        <Route path="/liver" element={<ProtectedRoute><Liver /></ProtectedRoute>} />
        <Route path="/anemia" element={<ProtectedRoute><Anemia /></ProtectedRoute>} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
