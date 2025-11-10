import React, { useState } from "react";

function UploadForm() {
  const [file, setFile] = useState(null);
  const [form, setForm] = useState({ description: "", address: "", landmark: "" });
  const [response, setResponse] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append("image", file);
    formData.append("description", form.description);
    formData.append("address", form.address);
    formData.append("landmark", form.landmark);

    const res = await fetch("http://127.0.0.1:5000/report", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setResponse(`✅ ${data.message} | Issue Type: ${data.issue_type}`);
  };

  return (
    <form onSubmit={handleSubmit} className="max-w-lg mx-auto bg-white shadow-md p-6 rounded-lg">
      <input type="file" onChange={(e) => setFile(e.target.files[0])} required />
      <input type="text" placeholder="Address" className="block w-full my-2 p-2 border rounded"
        onChange={(e) => setForm({ ...form, address: e.target.value })} required />
      <input type="text" placeholder="Landmark" className="block w-full my-2 p-2 border rounded"
        onChange={(e) => setForm({ ...form, landmark: e.target.value })} required />
      <textarea placeholder="Description" className="block w-full my-2 p-2 border rounded"
        onChange={(e) => setForm({ ...form, description: e.target.value })}></textarea>
      <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
        Submit Issue
      </button>
      <p className="mt-3 text-green-600">{response}</p>
    </form>
  );
}

export default UploadForm;
