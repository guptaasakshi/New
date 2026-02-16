import { Link, useNavigate } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";


function Sidebar({ isOpen, toggleSidebar }) {
    const navigate = useNavigate();

    const { logout } = useContext(AuthContext);

    const handleLogout = () => {
        logout();
        navigate("/");
    };

    return (
        <div
            style={{
                width: isOpen ? "250px" : "0px",
                height: "100vh",
                background: "#111",
                color: "white",
                position: "fixed",
                left: 0,
                top: 0,
                overflow: "hidden",
                transition: "0.3s",
                paddingTop: "60px"
            }}
        >
            <button
                onClick={toggleSidebar}
                style={{
                    position: "absolute",
                    top: "10px",
                    right: "10px"
                }}
            >
                ✖
            </button>

            <div style={{ padding: "20px" }}>
                <p>
                    <Link to="/history" style={{ color: "white" }}>
                        History
                    </Link>
                </p>

                <p onClick={handleLogout} style={{ cursor: "pointer" }}>
                    Logout
                </p>

                <p onClick={() => navigate("/")} style={{ cursor: "pointer" }}>
                    Go to Login
                </p>
            </div>
        </div>
    );
}

export default Sidebar;
