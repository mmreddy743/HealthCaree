import React, { useState } from 'react';

function AdmitPatient() {
    const [showForm, setShowForm] = useState(false);
    const [formData, setFormData] = useState({
        patientID: '',
        admissionDate: '',
        dischargeDate: '',
        reason: '',
        status: 'admitted',
    });
    const [submissionMessage, setSubmissionMessage] = useState('');

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prevState => ({
            ...prevState,
            [name]: value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const response = await fetch('http://127.0.0.1:5000/api/admissions', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData),
            });

            if (!response.ok) {
                throw new Error(`Error: ${response.statusText}`);
            }

            const data = await response.json();
            console.log('Success:', data);
            setSubmissionMessage('Patient admitted successfully');

            // Optionally reset form here if needed
            setFormData({
                patientID: '',
                admissionDate: '',
                dischargeDate: '',
                reason: '',
                status: 'admitted',
            });
        } catch (error) {
            console.error('Error submitting admission form:', error);
            setSubmissionMessage('Error admitting patient'); // Adjusted error message for clarity
        }
    };

    const toggleFormVisibility = () => {
        setShowForm(!showForm);
    };

    return (
        <div>
            <button onClick={toggleFormVisibility}>Admit Patient</button>
            {showForm && (
                <div style={{ display: 'flex', flexDirection: 'column', marginTop: '20px' }}>
                    <h2>Admit New Patient</h2>
                    <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                        <label htmlFor="patientID">Patient ID:</label>
                        <input
                            type="number"
                            id="patientID"
                            name="patientID"
                            value={formData.patientID}
                            onChange={handleChange}
                            required
                        />

                        <label htmlFor="admissionDate">Admission Date:</label>
                        <input
                            type="datetime-local"
                            id="admissionDate"
                            name="admissionDate"
                            value={formData.admissionDate}
                            onChange={handleChange}
                            required
                        />

                        <label htmlFor="dischargeDate">Discharge Date:</label>
                        <input
                            type="datetime-local"
                            id="dischargeDate"
                            name="dischargeDate"
                            value={formData.dischargeDate}
                            onChange={handleChange}
                        />

                        <label htmlFor="reason">Reason for Admission:</label>
                        <textarea
                            id="reason"
                            name="reason"
                            value={formData.reason}
                            onChange={handleChange}
                            required
                        />

                        <label htmlFor="status">Status:</label>
                        <select
                            id="status"
                            name="status"
                            value={formData.status}
                            onChange={handleChange}
                            required
                        >
                            <option value="admitted">Admitted</option>
                            <option value="discharged">Discharged</option>
                        </select>

                        <button type="submit">Submit Admission</button>
                    </form>
                    {submissionMessage && <p>{submissionMessage}</p>}
                </div>
            )}
        </div>
    );
}

export default AdmitPatient;
