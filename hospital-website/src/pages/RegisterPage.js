
import React, { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { useNavigate } from "react-router-dom";
import axios from "axios"; // Import axios for making HTTP requests

function RegisterPage(props) {
  const [username, setUsername] = useState("");
  const [pass, setPass] = useState("");
  const [name, setName] = useState("");
  const [answer1, setAnswer1] = useState("");
  const [answer2, setAnswer2] = useState("");
  const [usernameAvailable, setUsernameAvailable] = useState(true); // State to track username availability
  const [errorMessage, setErrorMessage] = useState(""); // State to store any error messages

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();

    // Check username availability before sending data
    const response = await axios.post("http://127.0.0.1:5000/checkUsername", {
      params: { username }, // Send username as a query parameter
    });
    console.log('I was triggered during componentDidMount')
    if (response.data.available) {
      setUsernameAvailable(true);
      setErrorMessage("");

      // Send data to server if username is available
      try {
        const data = {
          username,
          password: pass, // Assuming password is sent without modification
          name,
          answer1,
          answer2,
        };

        const response = await axios.post("/register", data); // Send POST request

        if (response.status === 200) {
          // Registration successful, redirect to login page
          navigate("/login");
        } else {
          // Handle unexpected response status
          console.error("Unexpected response status:", response.status);
          setErrorMessage("Registration failed, please try again later.");
        }
      } catch (error) {
        // Handle errors during submission
        console.error("Error:", error);
        setErrorMessage("Registration failed, please check your details.");
      }
    } else {
      setUsernameAvailable(false);
      setErrorMessage("Username already taken, please choose another.");
    }
  };

  // ... existing handle*Change functions
    const handleUsernameChange = (e) => {
        setUsername(e.target.value);
    }

    const handlePasswordChange = (e) => {
        setPass(e.target.value);
    }

    const handleNameChange = (e) => {
        setName(e.target.value);
    }

    const handleAnswer1Change = (e) => {
        setAnswer1(e.target.value);
    }

    const handleAnswer2Change = (e) => {
        setAnswer2(e.target.value);
    }

  return (
    <div className="Login">
      <div className="auth-form-container">
        <h2>Register</h2>
        <form className="register-form" onSubmit={handleSubmit}>
          {/* ... existing form fields */}
          <label htmlFor="name">Full name</label>
            <input value={name} name="name" onChange={handleNameChange} id="name" placeholder="John Smith"/>
            <label htmlFor="username">Username</label>
            <input value={username} type="username" onChange={handleUsernameChange} placeholder="username" id="username" name="username"/>
            <label htmlFor="password">Password</label>
            <input value={pass} type="password" onChange={handlePasswordChange} placeholder="*********" id="password" name="password"/>
            <label htmlFor="answer1">What is your mother's maiden name?</label>
            <input value={answer1} type="answer1" onChange={handleAnswer1Change} id="answer1" name="answer1"/>
            <label htmlFor="answer2">What city were you born in?</label>
            <input value={answer2} type="answer2" onChange={handleAnswer2Change} id="answer2" name="answer2"/>
            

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

