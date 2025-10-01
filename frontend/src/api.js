import axios from "axios";

// Configuración base de Axios para hablar con tu backend
const api = axios.create({
  baseURL: "http://127.0.0.1:8000/api/",
  timeout: 8000,
});

export default api;
