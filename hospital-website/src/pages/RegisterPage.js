import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

function RegisterPage(props) {
  const [username, setUsername] = useState("");
  const [pass, setPass] = useState("");
  const [name, setName] = useState("");
  const [answer1, setAnswer1] = useState(""); // Only one security question now
  const [errorMessage, setErrorMessage] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:5000/checkUsername", {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username }),
      });

      const usernameCheckResult = await response.json();

      if (usernameCheckResult.available) {
        setErrorMessage("");

        const registerResponse = await fetch("/register", {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            username,
            password: pass,
            name,
            answer1, // Only one answer now
          }),
        });

        if (registerResponse.ok) {
          navigate("/login");
        } else {
          setErrorMessage("Registration failed, please try again later.");
        }
      } else {
        setErrorMessage("Username already taken, please choose another.");
      }
    } catch (error) {
      console.error("Error:", error);
      setErrorMessage("Registration failed, please check your details.");
    }
  };

  const handleUsernameChange = (e) => {
    setUsername(e.target.value);
  };

  const handlePasswordChange = (e) => {
    setPass(e.target.value);
  };

  const handleNameChange = (e) => {
    setName(e.target.value);
  };

  const handleAnswer1Change = (e) => {
    setAnswer1(e.target.value);
  };

  return (
    <div className="Login">
      <div className="auth-form-container">
        <h2>Register</h2>
        <form className="register-form" onSubmit={handleSubmit}>
          <label htmlFor="name">Full name</label>
          <input value={name} name="name" onChange={handleNameChange} id="name" placeholder="John Smith"/>
          <label htmlFor="username">Username</label>
          <input value={username} type="username" onChange={handleUsernameChange} placeholder="username" id="username" name="username"/>
          <label htmlFor="password">Password</label>
          <input value={pass} type="password" onChange={handlePasswordChange} placeholder="*********" id="password" name="password"/>
          <label htmlFor="answer1">What is your mother's maiden name?</label>
          <input value={answer1} type="text" onChange={handleAnswer1Change} id="answer1" name="answer1"/>

          {errorMessage && <p className="error-message">{errorMessage}</p>}

          <button type="submit">Register</button>
        </form>

        <li>
          <Link to="/login">
            Already have an account? Login here
          </Link>
        </li>
      </div>
    </div>
  );
}

export default RegisterPage;
