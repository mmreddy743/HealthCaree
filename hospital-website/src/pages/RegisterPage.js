import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import '../styling/LoginPage.css'; // Make sure this path matches your file structure

function RegisterPage() {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [retypePassword, setRetypePassword] = useState('');
    const [firstName, setFirstName] = useState('');
    const [lastName, setLastName] = useState('');
    const [phoneNumber, setPhoneNumber] = useState('');
    const [role, setRole] = useState('');
    const [securityQuestion, setSecurityQuestion] = useState('');
    const [securityAnswer, setSecurityAnswer] = useState('');
    const [errorMessage, setErrorMessage] = useState('');

    const navigate = useNavigate();

    // Password validation function
    const isValidPassword = (password) => {
        const regex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;
        return regex.test(password);
    };

    const handleSubmit = async (e) => {
        e.preventDefault();

        // Check if passwords match
        if (password !== retypePassword) {
            setErrorMessage("Passwords do not match.");
            return;
        }

        // Validate password
        if (!isValidPassword(password)) {
            setErrorMessage("Password must be at least 8 characters long, include a number, a special character, and an uppercase letter.");
            return;
        }

        // Add other validation as necessary

        try {
            const response = await fetch("http://127.0.0.1:5000/api/register", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    email,
                    password,
                    firstName,
                    lastName,
                    phoneNumber,
                    role,
                    securityQuestion,
                    securityAnswer,
                }),
            });

            if (response.ok) {
              // Display registration success message
              setErrorMessage("Registration successful! Redirecting to login...");
          
              // Set a timeout to navigate after showing the message
              setTimeout(() => {
                  navigate("/login");
              }, 3000); 
            } else {
                const data = await response.json();
                setErrorMessage(data.message || "Registration failed, please try again later.");
            }
        } catch (error) {
            console.error("Registration error:", error);
            setErrorMessage("Registration failed, please check your details.");
        }
    };

    return (
        <div className="Login">
            <div className="auth-form-container">
                <h2>Register</h2>
                <form className="register-form" onSubmit={handleSubmit}>
                    <label htmlFor="email">Email</label>
                    <input value={email} onChange={e => setEmail(e.target.value)} type="email" id="email" name="email" placeholder="example@email.com" required />

                    <label htmlFor="password">Password</label>
                    <input value={password} onChange={e => setPassword(e.target.value)} type="password" id="password" name="password" placeholder="Enter password" required />

                    <label htmlFor="retypePassword">Retype Password</label>
                    <input value={retypePassword} onChange={e => setRetypePassword(e.target.value)} type="password" id="retypePassword" name="retypePassword" placeholder="Retype password" required />

                    <label htmlFor="firstName">First Name</label>
                    <input value={firstName} onChange={e => setFirstName(e.target.value)} type="text" id="firstName" name="firstName" placeholder="First Name" />

                    <label htmlFor="lastName">Last Name</label>
                    <input value={lastName} onChange={e => setLastName(e.target.value)} type="text" id="lastName" name="lastName" placeholder="Last Name" />

                    <label htmlFor="phoneNumber">Phone Number</label>
                    <input value={phoneNumber} onChange={e => setPhoneNumber(e.target.value)} type="text" id="phoneNumber" name="phoneNumber" placeholder="123-456-7890" />

                    <label htmlFor="role">Role</label>
                    <select value={role} onChange={e => setRole(e.target.value)} id="role" name="role" required>
                        <option value="">Select your role</option>
                        <option value="admin">Admin</option>
                        <option value="provider">Provider</option>
                        <option value="patient">Patient</option>
                    </select>

                    <label htmlFor="securityQuestion">Security Question</label>
                    <select value={securityQuestion} onChange={e => setSecurityQuestion(e.target.value)} id="securityQuestion" required>
                        <option value="">Select a Security Question</option>
                        <option value="motherMaidenName">What is your mother's maiden name?</option>
                        <option value="firstPet">What was the name of your first pet?</option>
                        <option value="birthCity">In what city were you born?</option>
                    </select>

                    <label htmlFor="securityAnswer">Security Answer</label>
                    <input value={securityAnswer} onChange={e => setSecurityAnswer(e.target.value)} type="text" id="securityAnswer" name="securityAnswer" placeholder="Answer" required />

                    {errorMessage && <p className="error-message">{errorMessage}</p>}

                    <button type="submit">Register</button>
                </form>

                <Link to="/login">Already have an account? Login here.</Link>
            </div>
        </div>
    );
}

export default RegisterPage;
