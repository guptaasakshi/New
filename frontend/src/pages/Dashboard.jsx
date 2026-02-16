import { useState } from "react";
import Sidebar from "../components/Sidebar";

function Dashboard() {
    const [isOpen, setIsOpen] = useState(false);

    const toggleSidebar = () => {
        setIsOpen(!isOpen);
    };

    return (
        <div>
            <button
                onClick={toggleSidebar}
                style={{
                    fontSize: "24px",
                    margin: "10px"
                }}
            >
                ☰
            </button>

            <Sidebar isOpen={isOpen} toggleSidebar={toggleSidebar} />

            <div style={{ marginLeft: isOpen ? "260px" : "0px", padding: "20px" }}>
                <h2>Music Dashboard</h2>
                <p>Yahan music generate hoga 🎵</p>
            </div>
        </div>
    );
}

export default Dashboard;
