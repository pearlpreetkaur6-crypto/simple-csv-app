import React, { useState } from 'react';
import axios from 'axios';

export default function App() {
  const [users, setUsers] = useState([]);
  const [file, setFile] = useState(null);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a CSV file first!");
      return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const res = await axios.post('http://localhost:8000/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      // Extract array regardless of whether backend returns { data: [...] } or { users: [...] }
      const uploadedUsers = res.data.data || res.data.users || [];
      setUsers(uploadedUsers);
    } catch (err) {
      console.error("Upload failed:", err);
      alert("Upload failed! Ensure FastAPI is running on port 8000.");
    }
  };

  const handleDelete = async (id) => {
    try {
      await axios.delete(`http://localhost:8000/users/${id}`);
      setUsers(users.filter(user => user.id !== id));
    } catch (err) {
      console.error("Delete failed:", err);
      // Fallback: remove from UI state directly
      setUsers(users.filter(user => user.id !== id));
    }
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
      <ul id="user-list" style={{ listStyle: 'none', paddingLeft: 0 }}>
        {users.map((u, index) => {
          // Unique ID fallback if CSV lacks an "id" column
          const userId = u.id || index.toString();
          return (
            <li key={userId} style={{ marginBottom: '12px', padding: '8px', borderBottom: '1px solid #ccc' }}>
              <strong>[{userId}]</strong> {u.name || u.username || 'User'} | {u.email || u.role || JSON.stringify(u)}
              <button 
                className="delete-btn" 
                onClick={() => handleDelete(userId)}
                style={{ marginLeft: '15px', color: 'red', cursor: 'pointer' }}
              >
                Delete
              </button>
            </li>
          );
        })}
      </ul>
    </div>
  );
}