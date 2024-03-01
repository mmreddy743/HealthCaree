import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import '../../styling/Dashboards.css'; // Ensure this path is correct for your project

function Payments() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  const toggleSidebar = () => {
    setIsSidebarOpen(!isSidebarOpen);
  };

  return (
    <div className="dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <button onClick={toggleSidebar}>☰</button>
        <div className="navbar-brand">Project Hospital</div>
        <div className="navbar-links">
          <Link to="/signup">Sign Up</Link>
          <Link to="/login">Login</Link>
        </div>
      </nav>

      {/* Sidebar */}
      <div className={`sidebar ${isSidebarOpen ? 'open' : ''}`}>
        <div className="sidebar-profile">
          <img src="/path-to-your-image.jpg" alt="Profile" />
        </div>
        <ul>
          <li><Link to="/patient-dashboard">Home</Link></li>
          <li><Link to="/make-appointment">My Appointments</Link></li>
          <li><Link to="/medical-records">Medical Records</Link></li>
          <li><Link to="/payments">Payments</Link></li>
          <li><Link to="/logout">Logout</Link></li>
        </ul>
      </div>

      {/* Main content area */}
      <div className={`main-content ${isSidebarOpen ? 'sidebar-open' : ''}`}>
        <h3>Make a Payment</h3>
        <div className="payment-form">
          <form>
            <input type="text" placeholder="Card Number" />
            <input type="text" placeholder="CVV" />
            <input type="text" placeholder="Amount" />
            <input type="month" placeholder="Expiration Date" />
            <input type="text" placeholder="Name on Card" />
            <button type="submit">Pay Now</button>
          </form>
        </div>

        <h3>Payment History</h3>
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Amount</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {/* Example payment data */}
            <tr>
              <td>2024-01-01</td>
              <td>$100</td>
              <td>Completed</td>
            </tr>
            <tr>
              <td>2024-02-01</td>
              <td>$200</td>
              <td>Pending</td>
            </tr>
            {/* Add more rows as needed */}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default Payments;
