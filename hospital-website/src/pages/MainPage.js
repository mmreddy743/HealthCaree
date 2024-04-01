import React from 'react';
import { Link } from 'react-router-dom';
import styles from '../styling/MainPage.module.css'; // Make sure the path matches your file structure

function MainPage() {
  return (
    <div className={styles.mainPage}>
      <nav className={styles.mainNav}>
        <div className={styles.logo}>Project Hospital</div>
        <div className={styles.navLinks}>
          <Link to="/signup">Sign Up</Link>
          <Link to="/login">Login</Link>
          <Link to= "/ForgotPasswordPage">Forgot Password</Link>
        </div>
      </nav>
      <div className={styles.mainContent}>
        <h1>Welcome to Project Hospital</h1>
        <p>Your one-stop solution for managing healthcare seamlessly.</p>
        <div className={styles.linksContainer}>
          <nav>
            <ul>
              <li><Link to="/admin-dashboard">Admin Page</Link></li>
              <li><Link to="/provider-dashboard">Provider Page</Link></li>
              <li><Link to="/patient-dashboard">Patient Page</Link></li>
              <li><Link to="/make-appointment">Appointment</Link></li>
              <li><Link to="/payments">Payments</Link></li>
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
