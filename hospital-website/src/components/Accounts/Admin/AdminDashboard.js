
import '../../../styling/Dashboards.css'; 
import React, { useState } from 'react';

function AdminDashboard() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  return (
    <div className="dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button> {/* Sidebar Toggle Button */}
        <h2>Admin Dashboard</h2>
        <div className="navbar-links">
          
          <a href="/doctors">Doctors</a>
          <a href="/admit-patient">Admit Patient</a>
          <a href="/discharge-patient">Discharge Patient</a>
          <a href="/patients">FacadeService</a>

          <a href="/logout">Logout</a>
        </div>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        {/* Circular image placeholder */}
        <div className="sidebar-profile">
          <img src="/path-to-your-image.jpg" alt="Profile" />
        </div>
        <ul>
          <li><a href="#">Dashboard</a></li>
          <li><a href="/admit-patient">Admit Patient</a></li>
          <li><a href="/discharge-patient">Discharge Patient</a></li>
          <li><a href="/patients">FacadeService</a></li> 
          <li><a href="#">Settings</a></li>
          <li><a href="#">Logout</a></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Scheduled Appointments</h3>
        <div className="appointments">
          <div className="appointment">Appointment 1 - Date & Time - Customer Name</div>
          <div className="appointment">Appointment 2 - Date & Time - Customer Name</div>
          <div className="appointment">Appointment 3 - Date & Time - Customer Name</div>
        </div>
      </div>
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Scheduled Appointments</h3>
        <div className="appointments">
          <div className="appointment">Appointment 1 - Date & Time - Customer Name</div>
          <div className="appointment">Appointment 2 - Date & Time - Customer Name</div>
          <div className="appointment">Appointment 3 - Date & Time - Customer Name</div>
        </div>
      </div>
    </div>
  );
}

export default AdminDashboard;
