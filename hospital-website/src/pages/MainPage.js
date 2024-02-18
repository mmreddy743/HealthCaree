// src/MainPage.js
import React from 'react';
import { Link } from 'react-router-dom';

function MainPage() {
  return (
    <div>
      <h1>Main Page</h1>
      <nav>
        <ul>
          <li><Link to="/admin-dashboard">Admin/Patient/Provider accounts</Link></li>
          <li><Link to="/make-appointment">Make Appointment</Link></li>
          <li><Link to="/view-appointment">View Appointments</Link></li>
          <li><Link to="/view-payments">Payments</Link></li>
          <li><Link to="/admit-patient">Admission</Link></li>
          <li><Link to="/discharge-patient">Discharge</Link></li>
        </ul>
      </nav>
    </div>
  );
}

export default MainPage;