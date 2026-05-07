import React, { useState } from 'react';

export default function Liver() {
  const [formData, setFormData] = useState({
    Age: 45, Gender: 1, Total_Bilirubin: 0.8, Direct_Bilirubin: 0.2, 
    Alkaline_Phosphotase: 180, Alamine_Aminotransferase: 40, 
    Aspartate_Aminotransferase: 45, Total_Protiens: 6.8, 
    Albumin: 3.5, Albumin_and_Globulin_Ratio: 1.1
  });
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setTimeout(() => {
      setResult({ has_disease: formData.Total_Bilirubin > 1.2, status: formData.Total_Bilirubin > 1.2 ? 'High Risk' : 'Low Risk', probability: 0.75 });
    }, 800);
  };

  return (
    <div>
      <h1 style={{fontSize: '2rem', marginBottom: '0.5rem'}}>Liver Disease Prediction</h1>
      <p style={{color: '#64748b', marginBottom: '2rem'}}>Assess Liver Disease risk markers.</p>
      
      <div className="card">
        <form onSubmit={handleSubmit} className="grid-2">
          {Object.keys(formData).map(key => (
            <div className="form-group" key={key}>
              <label className="form-label">{key.replace(/_/g, ' ')}</label>
              <input type="number" step="any" className="form-input" value={formData[key]} onChange={e => setFormData({...formData, [key]: e.target.value})} required />
            </div>
          ))}
          <div style={{gridColumn: '1 / -1', marginTop: '1rem'}}>
            <button type="submit" className="btn-primary">Run Liver Analysis</button>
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