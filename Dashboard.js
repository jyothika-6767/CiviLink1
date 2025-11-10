import React, { useEffect, useState } from "react";

function Dashboard() {
  const [issues, setIssues] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/issues")
      .then((res) => res.json())
      .then((data) => setIssues(data));
  }, []);

  return (
    <div className="max-w-4xl mx-auto mt-8">
      <h2 className="text-2xl font-semibold mb-4">📋 Reported Issues</h2>
      <table className="w-full border border-gray-300">
        <thead className="bg-blue-100">
          <tr>
            <th>Type</th><th>Address</th><th>Landmark</th><th>Status</th><th>Department</th>
          </tr>
        </thead>
        <tbody>
          {issues.map((i) => (
            <tr key={i.id} className="border-t">
              <td>{i.issue_type}</td>
              <td>{i.address}</td>
              <td>{i.landmark}</td>
              <td>{i.status}</td>
              <td>{i.department}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Dashboard;
