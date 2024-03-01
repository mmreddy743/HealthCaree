import React, { useState } from 'react';

function DischargePatient() {
    const [showForm, setShowForm] = useState(false);
    const [formData, setFormData] = useState({
        admission_id: '',
        discharge_date: '',
        notes: '',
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
            const response = await fetch('http://127.0.0.1:5000/api/discharge', {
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
            setSubmissionMessage('Patient discharged successfully');
            setFormData({
                admission_id: '',
                discharge_date: '',
                notes: '',
            });
        } catch (error) {
            console.error('Error submitting discharge form:', error);
            setSubmissionMessage('Error discharging patient'); // Adjusted for consistency
        }
    };

    const toggleFormVisibility = () => {
        setShowForm(!showForm);
    };

    return (
        <div>
            <button onClick={toggleFormVisibility}>Discharge Patient</button>
            {showForm && (
                <div style={{ display: 'flex', flexDirection: 'column', marginTop: '20px' }}>
                    <h2>Discharge Patient</h2>
                    <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                        <label htmlFor="admission_id">Admission ID:</label>
                        <input
                            type="number"
                            id="admission_id"
                            name="admission_id"
                            value={formData.admission_id}
                            onChange={handleChange}
                            required
                        />

                        <label htmlFor="discharge_date">Discharge Date:</label>
                        <input
                            type="datetime-local"
                            id="discharge_date"
                            name="discharge_date"
                            value={formData.discharge_date}
                            onChange={handleChange}
                        />

                        <label htmlFor="notes">After Visit Notes:</label>
                        <textarea
                            id="notes"
                            name="notes"
                            value={formData.notes}
                            onChange={handleChange}
                            required
                        />

                        <button type="submit">Submit Discharge</button>
                    </form>
                    {submissionMessage && <p>{submissionMessage}</p>}
                </div>
            )}
        </div>
    );
}

export default DischargePatient;
