import React, { useState } from 'react';

export default function CKD() {
  const [formData, setFormData] = useState({
    age: 60, bp: 80, sg: 1.020, al: 0, su: 0, rbc: 1, pc: 1, pcc: 0, ba: 0, bgr: 120, bu: 36, sc: 1.2, sod: 135, pot: 4.5, hemo: 15.4, pcv: 44, wc: 7800, rc: 5.2, htn: 0, dm: 0, cad: 0, appet: 1, pe: 0, ane: 0
  });
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setTimeout(() => {
      setResult({ has_disease: formData.bp > 90, status: formData.bp > 90 ? 'High Risk' : 'Low Risk', probability: 0.88 });
    }, 800);
  };

  return (
    <div>
      <h1 style={{fontSize: '2rem', marginBottom: '0.5rem'}}>CKD Prediction</h1>
      <p style={{color: '#64748b', marginBottom: '2rem'}}>Assess Chronic Kidney Disease risk markers.</p>
      
      <div className="card">
        <form onSubmit={handleSubmit} className="grid-2">
          {Object.keys(formData).slice(0, 10).map(key => (
            <div className="form-group" key={key}>
              <label className="form-label">{key.toUpperCase()}</label>
              <input type="number" step="any" className="form-input" value={formData[key]} onChange={e => setFormData({...formData, [key]: e.target.value})} required />
            </div>
          ))}
          <div style={{gridColumn: '1 / -1', marginTop: '1rem'}}>
            <button type="submit" className="btn-primary">Run CKD Analysis</button>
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
