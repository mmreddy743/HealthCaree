import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import '../../styling/Dashboards.css';

function MakeAppointment() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  // Dummy data for demonstration
  const [appointments, setAppointments] = useState([
    { id: 1, date: '2024-01-02', time: '10:00', doctor: 'Dr. Smith' },
    { id: 2, date: '2024-01-03', time: '11:00', doctor: 'Dr. Johnson' },
  ]);
  const [previousAppointments, setPreviousAppointments] = useState([
    { id: 1, date: '2023-12-25', time: '09:00', doctor: 'Dr. Carter', status: 'Completed' },
    { id: 2, date: '2023-12-20', time: '14:00', doctor: 'Dr. Allen', status: 'Completed' },
  ]);

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  const handleCancel = (id) => {
    // Placeholder function to simulate appointment cancellation
    setAppointments(appointments.filter(appointment => appointment.id !== id));
  };

  // Handle form submission
  const handleSubmit = async (event) => {
    event.preventDefault(); // Prevent default form submission

    const formData = new FormData(event.target);
    const appointmentData = {
      date: formData.get('date'), // Ensure your inputs have the 'name' attribute
      time: formData.get('time'),
      doctor: formData.get('doctor'),
    };

    try {
      const response = await fetch('http://127.0.0.1:5000/makeAppointment', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(appointmentData),
      });

      if (!response.ok) {
        throw new Error('Network response was not ok');
      }
      const responseData = await response.json();
      console.log(responseData); // Handle or display success message

      // Optionally, update your appointments state here with the new appointment
    } catch (error) {
      console.error('There was a problem with your fetch operation:', error);
      // Handle or display error message
    }
  };

  return (
    <div className="dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button>
        <h2>Make an Appointment</h2>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        <ul>
          <li><Link to="/patient-dashboard">Home</Link></li>
          <li><Link to="/make-appointment">Make Appointment</Link></li>
          <li><Link to="/payments">Payments</Link></li>
          <li><Link to="/logout">Logout</Link></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Schedule New Appointment</h3>
        <div className="appointment-form">
          <form onSubmit={handleSubmit}>
            <input name="date" type="date" placeholder="Select Date" required />
            <input name="time" type="time" placeholder="Select Time" required />
            <input name="doctor" type="text" placeholder="Doctor's Name" required />
            <button type="submit">Submit</button>
          </form>
        </div>

        <h3>Current Appointments</h3>
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Time</th>
              <th>Doctor</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {appointments.map((appointment) => (
              <tr key={appointment.id}>
                <td>{appointment.date}</td>
                <td>{appointment.time}</td>
                <td>{appointment.doctor}</td>
                <td>
                  <button onClick={() => alert("Update functionality to be implemented")}>Update</button>
                  <button onClick={() => handleCancel(appointment.id)}>Cancel</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>

        <h3>Previous Appointments</h3>
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Time</th>
              <th>Doctor</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {previousAppointments.map((appointment) => (
              <tr key={appointment.id}>
                <td>{appointment.date}</td>
                <td>{appointment.time}</td>
                <td>{appointment.doctor}</td>
                <td>{appointment.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default MakeAppointment;
