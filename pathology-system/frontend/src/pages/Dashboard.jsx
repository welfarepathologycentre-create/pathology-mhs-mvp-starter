import { useState } from "react";
import { addPatient } from "../api";

export default function Dashboard({ token }) {
  const [patient, setPatient] = useState({ name: "", age: "", gender: "" });

  const handleAdd = async () => {
    const res = await addPatient(token, patient);
    alert("Patient added: " + res.name);
  };

  return (
    <div>
      <h2>Dashboard</h2>
      <input placeholder="Name" onChange={e => setPatient({ ...patient, name: e.target.value })} />
      <input placeholder="Age" onChange={e => setPatient({ ...patient, age: e.target.value })} />
      <input placeholder="Gender" onChange={e => setPatient({ ...patient, gender: e.target.value })} />
      <button onClick={handleAdd}>Add Patient</button>
    </div>
  );
}