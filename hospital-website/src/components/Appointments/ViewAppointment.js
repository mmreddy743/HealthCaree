import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import '../../styling/Dashboards.css'; // Ensure the path is correct

function ViewAppointment() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  // Expanded example data structure for doctors with ID and specialization
  const doctorsAvailability = [
    { id: "D001", doctor: 'Dr. Smith', specialization: 'Cardiology', availableSlots: ['2024-01-02 10:00', '2024-01-02 14:00', '2024-01-03 11:00'] },
    { id: "D002", doctor: 'Dr. Johnson', specialization: 'Dermatology', availableSlots: ['2024-01-02 09:00', '2024-01-03 10:00', '2024-01-03 15:00'] },
    { id: "D003", doctor: 'Dr. Clark', specialization: 'Neurology', availableSlots: ['2024-01-02 08:00', '2024-01-03 09:00', '2024-01-03 14:00'] },
    { id: "D004", doctor: 'Dr. Wright', specialization: 'Pediatrics', availableSlots: ['2024-01-02 13:00', '2024-01-03 10:30', '2024-01-03 16:00'] },
    { id: "D005", doctor: 'Dr. Lopez', specialization: 'General Surgery', availableSlots: ['2024-01-02 11:00', '2024-01-03 12:00', '2024-01-03 17:00'] },
    // Add more doctors and slots as needed
  ];

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  return (
    <div className="dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button>
        <h2>View Available Appointments</h2>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        <ul>
          <li><Link to="/patient-dashboard">Home</Link></li>
          <li><Link to="/make-appointment">Make Appointment</Link></li>
          <li><Link to="/view-appointments">View Appointments</Link></li>
          <li><Link to="/payments">Payments</Link></li>
          <li><Link to="/logout">Logout</Link></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Select a Doctor and Time Slot</h3>
        {doctorsAvailability.map((doctor, index) => (
          <div key={index} className="doctor-availability">
            <h4>{`${doctor.doctor} (ID: ${doctor.id}) - Specialization: ${doctor.specialization}`}</h4>
            <table>
              <thead>
                <tr>
                  <th>Available Slots</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {doctor.availableSlots.map((slot, slotIndex) => (
                  <tr key={slotIndex}>
                    <td>{slot}</td>
                    <td><button onClick={() => alert(`Booking slot: ${slot} with ${doctor.doctor}`)}>Book</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ViewAppointment;
