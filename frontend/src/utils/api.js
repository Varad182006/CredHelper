/**
 * API utility for making HTTP requests to the backend.
 * Handles authentication tokens and error handling.
 */
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth APIs
export const authAPI = {
  signup: (data) => api.post('/auth/signup', data),
  login: (data) => api.post('/auth/login', data),
  getMe: () => api.get('/auth/me'),
};

// Card APIs
export const cardsAPI = {
  getAll: (params) => api.get('/cards', { params }),
  getById: (id) => api.get(`/cards/${id}`),
  create: (data) => api.post('/cards', data),
  update: (id, data) => api.put(`/cards/${id}`, data),
  delete: (id) => api.delete(`/cards/${id}`),
  getStats: () => api.get('/cards/stats/summary'),
};

// Recommendation APIs
export const recommendationsAPI = {
  getSingle: (data) => api.post('/recommend', data),
  getCombo: (data) => api.post('/recommend/combo', data),
  compare: (data, cardIds) => api.post('/recommend/compare', data, { params: { card_ids: cardIds } }),
  getCardsList: () => api.get('/recommend/cards/list'),
};

export default api;
