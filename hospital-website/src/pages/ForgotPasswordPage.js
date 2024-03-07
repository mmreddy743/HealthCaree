import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';

function ForgotPasswordPage() {
    const [email, setEmail] = useState('');
    const [newPassword, setNewPassword] = useState('');
    const [retypePassword, setRetypePassword] = useState('');
    const [securityQuestion, setSecurityQuestion] = useState('');
    const [securityAnswer, setSecurityAnswer] = useState('');
    const navigate = useNavigate();

    const handleSubmit = (e) => {
        e.preventDefault();
        // Here you should add your logic for password reset
        // This could include validating the inputs and sending them to your server
        // For demonstration purposes, I'm going to log the data and navigate to login
        console.log({ email, newPassword, retypePassword, securityQuestion, securityAnswer });
        
        // Assuming everything goes well, you could navigate to the login page:
        // navigate('/login');
    };

    return (
        <div className="ForgotPassword">
            <div className="reset-form-container">
                <h2>Reset Password</h2>
                <form className="reset-form" onSubmit={handleSubmit}>
                    <label htmlFor="email">Email</label>
                    <input 
                        type="email" 
                        id="email" 
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        placeholder="Enter your email"
                        required
                    />
                    <label htmlFor="newPassword">New Password</label>
                    <input 
                        type="password" 
                        id="newPassword" 
                        value={newPassword}
                        onChange={(e) => setNewPassword(e.target.value)}
                        placeholder="Enter new password"
                        required
                    />
                    <label htmlFor="retypePassword">Retype New Password</label>
                    <input 
                        type="password" 
                        id="retypePassword" 
                        value={retypePassword}
                        onChange={(e) => setRetypePassword(e.target.value)}
                        placeholder="Retype new password"
                        required
                    />
                    <label htmlFor="securityQuestion">Security Question</label>
                    <input 
                        type="text" 
                        id="securityQuestion" 
                        value={securityQuestion}
                        onChange={(e) => setSecurityQuestion(e.target.value)}
                        placeholder="Enter your security question"
                        required
                    />
                    <label htmlFor="securityAnswer">Answer</label>
                    <input 
                        type="text" 
                        id="securityAnswer" 
                        value={securityAnswer}
                        onChange={(e) => setSecurityAnswer(e.target.value)}
                        placeholder="Enter answer to security question"
                        required
                    />
                    <button type="submit">Reset Password</button>
                </form>
                <Link to="/login">Back to Login</Link>
            </div>
        </div>
    );
}

export default ForgotPasswordPage;
