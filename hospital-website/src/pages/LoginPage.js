import React, { useState } from "react";
import { Link } from 'react-router-dom';
import { useNavigate } from 'react-router-dom';
import '../styling/LoginPage.css'


function LoginPage (props) {
    const [username, setUsername] = useState('');
    const [pass, setPass] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        console.log(username);
    }

    const handleUsernameChange = (e) => {
        setUsername(e.target.value);
    }

    const handlePasswordChange = (e) => {
        setPass(e.target.value);
    }

    
    return (
      <div className="Login">
        <div className="auth-form-container">
            <h2>Login</h2>
        <form className="login-form" onSubmit={handleSubmit}>
            <label htmlFor="username">Username</label>
            <input value={username} type="username" onChange={handleUsernameChange} placeholder="username" id="username" name="username"/>
            <label htmlFor="password">Password</label>
            <input value={pass} type="password" onChange={handlePasswordChange} placeholder="*********" id="password" name="password"/>
            <button type= "submit">Log In</button>

        </form>
        <li><Link to="/register">Don't have an account? Register here.</Link></li>
        <button className="pw-button" onClick={() => props.onFormSwitch('register')}>Forgot Password?</button>
    </div>
    </div>
    )
}
export default LoginPage;