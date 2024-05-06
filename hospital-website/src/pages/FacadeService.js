import React, { useState } from 'react';

const PatientInfo = () => {
  const [patientId, setPatientId] = useState('');
  const [patient, setPatient] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchPatient = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(`http://127.0.0.1:5000/api/patients/${patientId}`);
      if (!response.ok) throw new Error('Failed to fetch patient data');
      const data = await response.json();
      setPatient(data);
    } catch (error) {
      setError(error.message);
    }
    setLoading(false);
  };

  return (
    <div>
      <h1>Patient Information</h1>
      <input
        type="text"
        value={patientId}
        onChange={(e) => setPatientId(e.target.value)}
        placeholder="Enter Patient ID"
      />
      <button onClick={fetchPatient} disabled={loading || !patientId}>
        {loading ? 'Loading...' : 'Get Patient'}
      </button>
      {error && <div style={{ color: 'red' }}>Error: {error}</div>}
      {patient && (
        <div>
          <h2>{patient.name?.[0]?.given.join(' ')} {patient.name?.[0]?.family}</h2>
          <p>Gender: {patient.gender || 'Unknown'}</p>
          <p>Birth Date: {patient.birthDate || 'Unknown'}</p>
          <p>Marital Status: {patient.maritalStatus?.text || 'Unknown'}</p>
          {renderAddresses(patient.address)}
          {renderTelecoms(patient.telecom)}
          {renderAppointments(patient.appointment)}
          {renderPayments(patient.payment)}
        </div>
      )}
    </div>
  );
};

function renderAddresses(addresses) {
  return (
    <div>
      <h3>Addresses:</h3>
      {addresses?.length > 0 ? (
        <ul>{addresses.map((addr, index) => (
          <li key={index}>
            {`${addr.line?.join(', ')}, ${addr.city}, ${addr.state}, ${addr.postalCode}`}
          </li>
        ))}</ul>
      ) : <p>No addresses available.</p>}
    </div>
  );
}

function renderTelecoms(telecoms) {
  return (
    <div>
      <h3>Contact Points (Telecom):</h3>
      {telecoms?.length > 0 ? (
        <ul>{telecoms.map((contact, index) => (
          <li key={index}>{`${contact.system}: ${contact.value}`}</li>
        ))}</ul>
      ) : <p>No contact info available.</p>}
    </div>
  );
}

function renderAppointments(appointments) {
  return (
    <div>
      <h3>Appointments:</h3>
      {appointments?.length > 0 ? (
        appointments.map((appointment, index) => (
          <div key={index}>
            <p>Date: {appointment.date || 'Unknown'}</p>
            <p>Status: {appointment.status || 'Unknown'}</p>
            <p>Reason: {appointment.reason || 'Unknown'}</p>
          </div>
        ))
      ) : <p>No appointments available.</p>}
    </div>
  );
}

function renderPayments(payments) {
  return (
    <div>
      <h3>Payments:</h3>
      {payments?.length > 0 ? (
        payments.map((payment, index) => (
          <div key={index}>
            <p>Date: {payment.date || 'Unknown'}</p>
            <p>Amount: {payment.amount || 'Unknown'}</p>
            <p>Method: {payment.method || 'Unknown'}</p>
            <p>Status: {payment.status || 'Unknown'}</p>
          </div>
        ))
      ) : <p>No payment info available.</p>}
    </div>
  );
}

export default PatientInfo;
