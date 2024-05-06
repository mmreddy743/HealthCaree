import React from 'react';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom';
import './App.css';

//Sam
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import ForgotPasswordPage from './pages/ForgotPasswordPage';

//Rohith
import MainPage from './pages/MainPage';
import AdminDashboard from './components/Accounts/Admin/AdminDashboard';
import PatientDashboard from './components/Accounts/Patient/PatientDashboard';
import ProviderDashboard from './components/Accounts/Provider/ProviderDashboard';
//styling rohith 
import './styling/Dashboards.css'


//Madhukar
import AdmitPatient from './components/Admissions/AdmitPatient'
import DischargePatient from './components/Discharges/DischargePatient'
import PatientInfo from './pages/FacadeService';

//Jin
import ChangeAppointment from './components/Appointments/ChangeAppointment'
import MakeAppointment from './components/Appointments/MakeAppointment'
import ViewAppointment from './components/Appointments/ViewAppointment'
import MakePayments from './components/Payments/MakePayments'
import ViewPayments from './components/Payments/ViewPayments'
import Payments from './components/Payments/Payments'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/signup" element={<RegisterPage />} />
        <Route path="/ForgotPasswordPage" element={<ForgotPasswordPage />} />

        <Route path="/" element={<MainPage />} />
        <Route path="/admin-dashboard" element={<AdminDashboard />} />
        <Route path="/patient-dashboard" element={<PatientDashboard />} />
        <Route path="/provider-dashboard" element={<ProviderDashboard />} />
        <Route path="/admit-patient" element={<AdmitPatient />} />
        <Route path="/change-appointment" element={<ChangeAppointment />} />
        <Route path="/make-appointment" element={<MakeAppointment />} />
        <Route path="/view-appointment" element={<ViewAppointment />} />
        <Route path="/discharge-patient" element={<DischargePatient />} />
        <Route path="/make-payments" element={<MakePayments />} />
        <Route path="/view-payments" element={<ViewPayments />} />
        <Route path="/payments" element={<Payments />} />
        <Route path="/patients" element={<PatientInfo />} /> 
      </Routes>
    </Router>
  );
}

export default App;