import axios from 'axios';

// In dev, call backend directly to avoid flaky CRA proxy behavior on some POST requests.
// In production (e.g. Vercel): set REACT_APP_BACKEND_URL to your deployed backend URL so
// login, signup, and all API calls work. If unset, requests go to same-origin /api (no backend on Vercel).
const isDevOrigin =
  typeof window !== 'undefined' &&
  ['localhost', '127.0.0.1'].includes(window.location?.hostname) &&
  (window.location?.port === '3000' || window.location?.port === '');
const DEFAULT_DEV_BACKEND = 'http://127.0.0.1:8000';
const configuredBackend = (process.env.REACT_APP_BACKEND_URL || '').trim();
const BACKEND_URL = configuredBackend || (isDevOrigin ? DEFAULT_DEV_BACKEND : '');
const API_BASE = BACKEND_URL ? BACKEND_URL.replace(/\/api\/?$/, '') + '/api' : '/api';

const api = axios.create({
  baseURL: API_BASE,
  headers: { 'Content-Type': 'application/json' },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Access tokens are short-lived (30 min); the backend issues a refresh token at login.
// Share one in-flight refresh so parallel 401s don't each rotate the token.
let refreshPromise = null;
const refreshAccessToken = () => {
  const refreshToken = localStorage.getItem('refresh_token');
  if (!refreshToken) return Promise.reject(new Error('No refresh token'));
  if (!refreshPromise) {
    refreshPromise = axios
      .post(`${API_BASE}/auth/refresh`, { refresh_token: refreshToken })
      .then((res) => {
        localStorage.setItem('access_token', res.data.access_token);
        if (res.data.refresh_token) localStorage.setItem('refresh_token', res.data.refresh_token);
        return res.data.access_token;
      })
      .finally(() => {
        refreshPromise = null;
      });
  }
  return refreshPromise;
};

const clearSession = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
};

// Handle auth errors: don't redirect for auth endpoints (login/register/google) so user sees error message
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const original = error.config || {};
    const url = original.url ?? '';
    const isMe = url.includes('/auth/me');
    const isAuthEndpoint = /\/auth\/(me|login|register|google|refresh|send-signup-otp|verify-signup-otp)/.test(url);

    // Expired access token: refresh once and replay the request before giving up on the session.
    if (error.response?.status === 401 && (isMe || !isAuthEndpoint) && !original._retried && localStorage.getItem('refresh_token')) {
      original._retried = true;
      try {
        const token = await refreshAccessToken();
        original.headers = original.headers || {};
        original.headers.Authorization = `Bearer ${token}`;
        return api(original);
      } catch (refreshError) {
        // fall through to the logged-out handling below
      }
    }

    if (isMe) {
      clearSession();
      return Promise.reject(error);
    }
    // On 401, only clear and redirect for protected routes — not for login/register so toast shows
    if (error.response?.status === 401 && !isAuthEndpoint) {
      clearSession();
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default api;
export { API_BASE };
