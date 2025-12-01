import React, { useEffect, useState } from "react";

export default function Home() {
  const [dashboard, setDashboard] = useState({});

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await fetch("http://127.0.0.1:8001/dashboard");
        const data = await res.json();
        if (data.status === "success") setDashboard(data.data);
      } catch (err) {
        console.error("Error fetching dashboard:", err);
        setDashboard({ total_users: 0, active_tasks: 0, messages: 0 });
      }
    };
    fetchData();
  }, []);

  const handleLogout = () => {
    localStorage.removeItem("user");
    window.location.href = "/login";
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Home Page</h1>
      <p>Welcome to your Dashboard!</p>
      <p>Total Users: {dashboard.total_users || 0}</p>
      <p>Active Tasks: {dashboard.active_tasks || 0}</p>
      <p>Messages: {dashboard.messages || 0}</p>
      <button
        onClick={handleLogout}
        style={{
          padding: "10px",
          marginTop: "20px",
          backgroundColor: "#3b82f6",
          color: "white",
          border: "none",
        }}
      >
        Logout
      </button>
    </div>
  );
}





