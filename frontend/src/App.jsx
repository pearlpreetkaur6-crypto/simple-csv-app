import React, { useState } from 'react';
import axios from 'axios';

export default function App() {
  const [users, setUsers] = useState([]);
  const [file, setFile] = useState(null);

  const handleUpload = async () => {
    if (!file) return;
    const formData = new FormData();
    formData.append('file', file);
    
    const res = await axios.post('http://localhost:8000/upload', formData);
    setUsers(res.data.data);
  };

  const handleDelete = async (id) => {
    await axios.delete(`http://localhost:8000/users/${id}`);
    setUsers(users.filter(user => user.id !== id));
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>CSV User Manager</h1>

      <div>
        <input 
          id="file-input" 
          type="file" 
          accept=".csv" 
          onChange={(e) => setFile(e.target.files[0])} 
        />
        <button id="upload-btn" onClick={handleUpload}>Upload CSV</button>
      </div>

      <hr />

      <h2>User List ({users.length} Records)</h2>
      <ul id="user-list">
        {users.map(u => (
          <li key={u.id} style={{ marginBottom: '12px' }}>
            <strong>[{u.id}]</strong> {u.name} | Joined: {u.date_joined} | Age: {u.age} | Active: {u.is_active} | Salary: ${u.salary}
            <button 
              className="delete-btn" 
              onClick={() => handleDelete(u.id)}
              style={{ marginLeft: '10px' }}
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}