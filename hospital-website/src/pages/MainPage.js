import { Link } from 'react-router-dom';

import React from 'react';
import styles from '../styling/MainPage.module.css'  
// Used modules because not to overlap this css settings on redirected pages


function MainPage() {
  return (
    <div className={styles.mainPage}>
      <nav className={styles.mainNav}>
        <div className={styles.logo}>
          Project Hospital
        </div>
        <div className={styles.navLinks}>
          <Link to="/signup">Sign Up</Link>
          <Link to="/login">Login</Link>
        </div>
      </nav>
      <div className={styles.mainContent}>
        <h1>Welcome to Project Hospital</h1>
        <p>Your one-stop solution for managing healthcare seamlessly.</p>
        <div className={styles.linksContainer}>
          {/* Remove after development */}
          <nav>
            <ul>
              <li><Link to="/admin-dashboard">Admin Page</Link></li>
              <li><Link to="/provider-dashboard">Provider Page</Link></li>
              <li><Link to="/patient-dashboard">Patient Page</Link></li>
              <li><Link to="/make-appointment">Make Appointment</Link></li>
              <li><Link to="/view-appointment">View Appointments</Link></li>
              <li><Link to="/view-payments">Payments</Link></li>
              <li><Link to="/admit-patient">Admission</Link></li>
              <li><Link to="/discharge-patient">Discharge</Link></li>
            </ul>
          </nav>
        </div>
      </div>
    </div>
  );
}

export default MainPage;

