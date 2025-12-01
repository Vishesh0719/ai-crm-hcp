import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "./pages/Home";   // Capital H
import Login from "./pages/Login"; // Capital L

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </Router>
  );
}

export default App;
