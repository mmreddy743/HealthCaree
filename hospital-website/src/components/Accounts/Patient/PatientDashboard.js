import '../../../styling/Dashboards.css'; 
import React, { useState } from 'react';


function PatientDashboard() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  return (
    <div className="dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button>
        <h2>Patient Dashboard</h2>
        <div className="navbar-links">
          <a href="/my-profile">My Profile</a>
          <a href="/logout">Logout</a>
        </div>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        <div className="sidebar-profile">
          <img src="/path-to-your-image.jpg" alt="Profile" />
        </div>
        <ul>
          <li><a href="#">Home</a></li>
          <li><a href="#">My Appointments</a></li>
          <li><a href="#">Medical Records</a></li>
          <li><a href="#">Logout</a></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Welcome to the Patient Dashboard</h3>
        {/* Schedule Appointment Form */}
        <div className="appointment-form">
          <h4>Schedule an Appointment</h4>
          <form>
            <input type="date" placeholder="Select Date" />
            <input type="time" placeholder="Select Time" />
            <button type="submit">Schedule</button>
          </form>
        </div>

        {/* Appointments & Previous Visits */}
        <div className="appointment-sections">
          <div className="scheduled-appointments">
            <h4>Scheduled Appointments</h4>
            {/* Placeholder for content */}
            <p>No upcoming appointments.</p>
          </div>
          <div className="previous-visits">
            <h4>Previous Visits</h4>
            {/* Placeholder for content */}
            <p>No previous visits recorded.</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default PatientDashboard;
