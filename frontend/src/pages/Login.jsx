import { useNavigate } from "react-router-dom";
import { useContext, useState } from "react";
import { AuthContext } from "../context/AuthContext";
import { loginUser } from "../api/authApi";

function Login() {
    const navigate = useNavigate();
    const { login } = useContext(AuthContext);

    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");

    const handleLogin = async () => {
        try {
            const result = await loginUser(
                username.trim(),
                password.trim()
            );

            console.log("Login Response:", result);  // DEBUG

            if (result.access_token) {
                localStorage.setItem("token", result.access_token);
                login();
                navigate("/dashboard");
            } else {
                alert("Invalid credentials");
            }

        } catch (err) {
            console.error(err);
        }
    };



    return (
        <div>
            <h2>Login Page</h2>

            <input
                type="text"
                placeholder="Username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
            />
            <br /><br />

            <input
                type="password"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
            />
            <br /><br />

            <button onClick={handleLogin}>Login</button>
        </div>
    );
}

export default Login;
