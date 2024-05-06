import React, { useState } from 'react';
import '../../../styling/Dashboards.css'; 

function ProviderDashboard() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  return (
    <div className="dashboard"> 
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button>
        <h2>Provider Dashboard</h2>
        <div className="navbar-links">
          <a href="/my-profile">My Profile</a>
          <a href="/patients">FacadeService</a>
          

          <a href="/logout">Logout</a>
        </div>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        <div className="sidebar-profile">
          <img src="/path-to-your-image.jpg" alt="Profile" /> {/* Placeholder for provider's profile image */}
        </div>
        <ul>
          <li><a href="#">Home</a></li>
          
          <li><a href="#">Scheduled Appointments</a></li>
          <li><a href="#">Logout</a></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Welcome to the Provider Dashboard</h3>
        <div className="appointments">
          {/* Example Scheduled Appointments */}
          <div className="appointment">
            <h4>Appointment 1</h4>
            <p>Date: 2024-02-24</p>
            <p>Time: 10:00 AM</p>
            <p>Patient: John Doe</p>
          </div>
          <div className="appointment">
            <h4>Appointment 2</h4>
            <p>Date: 2024-02-25</p>
            <p>Time: 11:00 AM</p>
            <p>Patient: Jane Smith</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProviderDashboard;
