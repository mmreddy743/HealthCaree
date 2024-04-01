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
        {/* <div className="appointment-form">
          <form>
            <input type="date" placeholder="Select Date" required />
            <input type="time" placeholder="Select Time" required />
            <input type="text" placeholder="Doctor's Name" required />
            <button type="submit">Submit</button>
          </form>
        </div> */}
        <p>To book an appointment, please view the available times and select your preferred slot.</p>
        <Link to="/view-appointment"><button>View Available Appointments</button></Link>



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
