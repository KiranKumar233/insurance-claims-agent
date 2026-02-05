// import logo from './logo.svg';
// import './App.css';

// function App() {
//   return (
//     <div className="App">
//       <header className="App-header">
//         <img src={logo} className="App-logo" alt="logo" />
//         <p>
//           Edit <code>src/App.js</code> and save to reload.
//         </p>
//         <a
//           className="App-link"
//           href="https://reactjs.org"
//           target="_blank"
//           rel="noopener noreferrer"
//         >
//           Learn React
//         </a>
//       </header>
//     </div>
//   );
// }

// export default App;
import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setResult(null);
    setError("");
  };

  const submit = async () => {
    if (!file) {
      alert("Please upload a FNOL PDF file");
      return;
    }

    setLoading(true);
    setError("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/process-claim/",
        {
          method: "POST",
          body: formData,
        }
      );

      if (!response.ok) {
        throw new Error("Backend error");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      console.error(err);
      setError("❌ Unable to connect to backend. Is Django running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>FNOL Claims Processing</h1>
        <p>Autonomous Insurance Claim Routing System</p>
      </header>

      <div className="card">
        <h2>Upload FNOL Document</h2>

        <input
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          className="file-input"
        />

        <button onClick={submit} disabled={loading}>
          {loading ? "Processing..." : "Submit Claim"}
        </button>

        {error && <p className="error">{error}</p>}
      </div>

      {result && (
        <div className="result-grid">
          <div className="result-card">
            <h3>Extracted Fields</h3>
            <pre>{JSON.stringify(result.extractedFields, null, 2)}</pre>
          </div>

          <div className="result-card">
            <h3>Missing Fields</h3>
            {result.missingFields.length > 0 ? (
              <ul>
                {result.missingFields.map((field, index) => (
                  <li key={index}>{field}</li>
                ))}
              </ul>
            ) : (
              <p className="success">No missing fields 🎉</p>
            )}
          </div>

          <div className="result-card highlight">
            <h3>Recommended Route</h3>
            <p className="route">{result.recommendedRoute}</p>
            <p className="reason">{result.reasoning}</p>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
