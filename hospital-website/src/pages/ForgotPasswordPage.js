import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';

function ForgotPasswordPage() {
    const [email, setEmail] = useState('');
    const [newPassword, setNewPassword] = useState('');
    const [retypePassword, setRetypePassword] = useState('');
    const [securityQuestion, setSecurityQuestion] = useState('');
    const [securityAnswer, setSecurityAnswer] = useState('');
    const [resetError, setResetError] = useState('');
    const navigate = useNavigate();

    const handleSubmit = async (e) => {
        e.preventDefault();

        // Validate inputs, for example, check if passwords match
        if (newPassword !== retypePassword) {
            setResetError("Passwords do not match.");
            return;
        }

        try {
            const response = await fetch('http://127.0.0.1:5000/api/reset-password', { // Replace with your actual endpoint
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    email,
                    newPassword, // Make sure the backend hashes the password before storing
                    securityQuestion,
                    securityAnswer,
                }),
            });

            const data = await response.json();
            if (response.ok) {
                navigate('/login'); // Redirect to login page upon successful password reset
            } else {
                setResetError(data.message || 'Failed to reset password, please check your details and try again.');
            }
        } catch (error) {
            console.error('Reset password error:', error);
            setResetError('Reset password failed due to technical issues, please try again later.');
        }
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
                    <select 
                        id="securityQuestion" 
                        value={securityQuestion}
                        onChange={(e) => setSecurityQuestion(e.target.value)}
                        required>
                        <option value="">Select a security question</option>
                        <option value="motherMaidenName">What is your mother's maiden name?</option>
                        <option value="firstPet">What was the name of your first pet?</option>
                        <option value="birthCity">In what city were you born?</option>
                    </select>
                    <label htmlFor="securityAnswer">Security Answer</label>
                    <input 
                        type="text" 
                        id="securityAnswer" 
                        value={securityAnswer}
                        onChange={(e) => setSecurityAnswer(e.target.value)}
                        placeholder="Enter answer to security question"
                        required
                    />
                    <button type="submit">Reset Password</button>
                    {resetError && <div className="error-message">{resetError}</div>}
                </form>
                <Link to="/login">Back to Login</Link>
            </div>
        </div>
    );
}

export default ForgotPasswordPage;
