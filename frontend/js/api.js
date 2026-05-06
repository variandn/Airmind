const API_BASE_URL = "http://127.0.0.1:8000";

const api = {
    // Helper to get headers with token
    getHeaders() {
        const token = localStorage.getItem("token");
        return {
            "Content-Type": "application/json",
            "Authorization": token ? `Bearer ${token}` : ""
        };
    },

    async post(endpoint, data) {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "POST",
            headers: this.getHeaders(),
            body: JSON.stringify(data)
        });
        const result = await response.json();
        if (!response.ok) {
            // Handle FastAPI validation list or string detail
            const msg = Array.isArray(result.detail) 
                ? result.detail.map(e => `${e.loc[1]}: ${e.msg}`).join(", ") 
                : (result.detail || "Request failed");
            throw new Error(msg);
        }
        return result;
    },

    async get(endpoint) {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "GET",
            headers: this.getHeaders()
        });
        const result = await response.json();
        if (!response.ok) {
            const msg = Array.isArray(result.detail) 
                ? result.detail.map(e => `${e.loc[1]}: ${e.msg}`).join(", ") 
                : (result.detail || "Request failed");
            throw new Error(msg);
        }
        return result;
    },

    // Specific Auth calls
    async login(username, password) {
        const result = await this.post("/auth/login", { username, password });
        localStorage.setItem("token", result.access_token);
        return result;
    },

    async register(username, email, password) {
        return await this.post("/auth/register", { username, email, password });
    },

    logout() {
        localStorage.removeItem("token");
        window.location.href = "index.html";
    }
};
