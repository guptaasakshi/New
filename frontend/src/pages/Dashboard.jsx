import { useState, useEffect } from "react";
import Sidebar from "../components/Sidebar";
import { getProtectedData } from "../api/protectedApi";

function Dashboard() {
    const [isOpen, setIsOpen] = useState(false);
    const [message, setMessage] = useState("");

    const [prompt, setPrompt] = useState("");
    const [result, setResult] = useState("");

    const toggleSidebar = () => {
        setIsOpen(!isOpen);
    };

    const handleGenerate = async () => {
        try {
            const response = await fetch("http://127.0.0.1:8000/generate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${localStorage.getItem("token")}`
                },
                body: JSON.stringify({ prompt: prompt })
            });

            const data = await response.json();
            setResult(data.output);
        } catch (error) {
            console.error(error);
        }
    };

    useEffect(() => {
        const fetchData = async () => {
            try {
                const data = await getProtectedData();
                setMessage(data.message);
            } catch (error) {
                console.error(error);
                setMessage("Unauthorized ❌");
            }
        };

        fetchData();
    }, []);

    return (
        <div>
            <button
                onClick={toggleSidebar}
                style={{ fontSize: "24px", margin: "10px" }}
            >
                ☰
            </button>

            <Sidebar isOpen={isOpen} toggleSidebar={toggleSidebar} />

            <div style={{ marginLeft: isOpen ? "260px" : "0px", padding: "20px" }}>
                <h2>Music Dashboard</h2>
                <p>{message}</p>
                <br />

                <input
                    type="text"
                    placeholder="Enter mood..."
                    value={prompt}
                    onChange={(e) => setPrompt(e.target.value)}
                />

                <br /><br />

                <button onClick={handleGenerate}>
                    Generate Music
                </button>

                <br /><br />

                <p>{result}</p>
            </div>
        </div>
    );
}

export default Dashboard;
