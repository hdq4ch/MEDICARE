import React, { useState } from 'react';

export default function Anemia() {
  const [formData, setFormData] = useState({
    Hemoglobin: 12.0, RBC_Count: 4.2, Plasma_Iron: 60, Ferritin: 30, Transferrin: 220
  });
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setTimeout(() => {
      setResult({ has_disease: formData.Hemoglobin < 11.5, status: formData.Hemoglobin < 11.5 ? 'High Risk' : 'Low Risk', probability: 0.81 });
    }, 800);
  };

  return (
    <div>
      <h1 style={{fontSize: '2rem', marginBottom: '0.5rem'}}>Anemia Prediction</h1>
      <p style={{color: '#64748b', marginBottom: '2rem'}}>Assess Anemia risk parameters.</p>
      
      <div className="card">
        <form onSubmit={handleSubmit} className="grid-2">
          {Object.keys(formData).map(key => (
            <div className="form-group" key={key}>
              <label className="form-label">{key.replace(/_/g, ' ')}</label>
              <input type="number" step="any" className="form-input" value={formData[key]} onChange={e => setFormData({...formData, [key]: e.target.value})} required />
            </div>
          ))}
          <div style={{gridColumn: '1 / -1', marginTop: '1rem'}}>
            <button type="submit" className="btn-primary">Run Anemia Analysis</button>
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