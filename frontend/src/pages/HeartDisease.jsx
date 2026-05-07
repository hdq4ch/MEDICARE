import React, { useState } from 'react';
import api from '../api';

export default function HeartDisease() {
  const [formData, setFormData] = useState({
    age: 55, sex: 1, cp: 0, trestbps: 140, chol: 240, 
    fbs: 0, restecg: 1, thalach: 150, exang: 0, 
    oldpeak: 1.5, slope: 1, ca: 0, thal: 2
  });
  
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      // Mock call if backend not ready
      // const res = await api.post('/predict/heart', formData);
      // setResult(res.data);
      
      setTimeout(() => {
        setResult({
          has_disease: parseInt(formData.cp) > 1,
          probability: 0.76,
          status: parseInt(formData.cp) > 1 ? 'High Risk' : 'Low Risk'
        });
        setLoading(false);
      }, 1000);
      
    } catch (err) {
      console.error(err);
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({...formData, [e.target.name]: e.target.value});
  };

  return (
    <div>
      <h1 style={{fontSize: '2rem', marginBottom: '0.5rem'}}>Heart Disease Prediction</h1>
      <p style={{color: '#64748b', marginBottom: '2rem'}}>Enter clinical parameters to assess cardiovascular disease risk probability.</p>
      
      <div className="card">
        <form onSubmit={handleSubmit} className="grid-2">
          {Object.keys(formData).map(key => (
            <div className="form-group" key={key}>
              <label className="form-label" style={{textTransform: 'capitalize'}}>{key}</label>
              <input 
                type="number" step="any"
                className="form-input" 
                name={key}
                value={formData[key]}
                onChange={handleChange}
                required
              />
            </div>
          ))}
          <div style={{gridColumn: '1 / -1', marginTop: '1rem'}}>
            <button type="submit" className="btn-primary" disabled={loading}>
              {loading ? 'Analyzing...' : 'Generate Prediction'}
            </button>
          </div>
        </form>
      </div>

      {result && (
        <div className={`result-card ${result.has_disease ? 'result-high' : 'result-low'}`}>
          <h2 style={{margin: '0 0 0.5rem 0'}}>Risk Status: {result.status}</h2>
          <p style={{margin: 0, fontSize: '1.1rem'}}>Probability: {(result.probability * 100).toFixed(1)}%</p>
        </div>
      )}
    </div>
  );
}