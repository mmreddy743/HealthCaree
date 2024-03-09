import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import '../styling/LoginPage.css';

function LoginPage() {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loginError, setLoginError] = useState('');
    const navigate = useNavigate();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoginError(''); // Clear previous errors

        try {
            const response = await fetch('http://127.0.0.1:5000/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email, password }),
            });

            const data = await response.json();
            if (response.ok) {
                console.log('Login successful:', data); // Debugging purpose, remove in production
                localStorage.setItem('userToken', data.token); // Store token
                localStorage.setItem('userRole', data.role); // Store role for further usage

                // Redirect based on the role
                switch (data.role) {
                    case 'admin':
                        navigate('/admin-dashboard');
                        break;
                    case 'patient':
                        navigate('/patient-dashboard');
                        break;
                    case 'provider':
                        navigate('/provider-dashboard');
                        break;
                    default:
                        navigate('/'); // Redirect to a default page if the role is unknown
                }
            } else {
                setLoginError(data.message || 'Failed to login, please check your credentials.');
            }
        } catch (error) {
            console.error('Login error:', error);
            setLoginError('Login failed due to technical issues, please try again later.');
        }
    };

    const handleEmailChange = (e) => {
        setEmail(e.target.value);
    };

    const handlePasswordChange = (e) => {
        setPassword(e.target.value);
    };

    return (
        <div className="Login">
            <div className="auth-form-container">
                <h2>Login</h2>
                <form className="login-form" onSubmit={handleSubmit}>
                    <label htmlFor="email">Email</label>
                    <input 
                        value={email} 
                        type="email"
                        onChange={handleEmailChange} 
                        placeholder="example@email.com" 
                        id="email" 
                        name="email"
                        required 
                    />
                    <label htmlFor="password">Password</label>
                    <input 
                        value={password} 
                        type="password" 
                        onChange={handlePasswordChange} 
                        placeholder="********" 
                        id="password" 
                        name="password"
                        required 
                    />
                    <button type="submit">Log In</button>
                    {loginError && <p className="error-message">{loginError}</p>}
                </form>
                <ul className="login-links">
                    <li><Link to="/signup">Don't have an account? Register here.</Link></li>
                    <li><Link to="/ForgotPasswordPage">Forgot password? Click here to reset.</Link></li>
                </ul>
            </div>
        </div>
    );
}

export default LoginPage;
