import axios from "axios";

const api = axios.create({
  baseURL: "https://atbackend-sca-hardware-inventory-vue.onrender.com",
  // baseURL: "http://localhost:8000",

  headers: {
    "Content-Type": "application/json",
  },
});

// Add a request interceptor
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('ckt_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
