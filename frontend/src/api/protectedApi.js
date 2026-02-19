export const getProtectedData = async () => {
    const token = localStorage.getItem("token");

    const response = await fetch("http://127.0.0.1:8000/protected", {
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    if (!response.ok) {
        throw new Error("Unauthorized");
    }

    return await response.json();
};
