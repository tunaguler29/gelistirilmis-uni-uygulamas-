/**
import { useState } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css' **/

import { Routes, Route } from "react-router-dom";
import RegisterPage from "./pages/RegisterPage";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<div>Home</div>} />
      <Route path="/cafeteria" element={<div>Cafeteria</div>} />
      <Route path="/courses" element={<div>Courses</div>} />
      <Route path="/login" element={<div>Login</div>} />
      <Route path="/register" element={<RegisterPage />} />
      {/* This should always at the bottom of the return. It handles paths that not written in return */}
      <Route path="*" element={<div>404</div>} />
    </Routes>
  );
}
