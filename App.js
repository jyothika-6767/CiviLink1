import React from "react";
import UploadForm from "./components/UploadForm";
import Dashboard from "./components/Dashboard";

function App() {
  return (
    <div className="min-h-screen bg-gray-50 text-gray-900 p-6">
      <h1 className="text-3xl font-bold text-center text-blue-600 mb-6">
        CiviLink – AI-Powered Civic Issue Reporter
      </h1>
      <UploadForm />
      <Dashboard />
    </div>
  );
}

export default App;
