# 🛠️ How to Run Air-Health AI

Follow these instructions to set up and run the Air-Health AI project on your local machine.

## 📋 Prerequisites

Ensure you have the following installed:
- **Python 3.10 or higher**
- **pip** (Python package manager)
- **A modern web browser** (Chrome, Firefox, or Edge)
- **MongoDB Atlas Account** (or a local MongoDB instance)

---

## ⚙️ Step 1: Environment Setup

1. **Navigate to the project directory**:
   ```powershell
   cd d:\p\airpurification\air-health-ai
   ```

2. **Create a Virtual Environment** (Recommended):
   ```powershell
   python -m venv venv
   ```

3. **Activate the Virtual Environment**:
   - **Windows**:
     ```powershell
     .\venv\Scripts\activate
     ```
   - **Mac/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

---

## 🔑 Step 2: Configuration

The project uses a `.env` file for configuration. Ensure your `air-health-ai/.env` file contains the following (replace placeholders if necessary):

```ini
MONGODB_URL=your_mongodb_connection_string
JWT_SECRET=your_super_secret_jwt_key
OPENAQ_API_KEY=your_openaq_key
GEMINI_API_KEY=your_google_gemini_key
```

> [!NOTE]
> A default `.env` has already been prepared with the necessary keys for immediate testing.

---

## 🚀 Step 3: Running the Application

### 1. Start the Backend API
Navigate to the root directory `air-health-ai` and run:
```powershell
# Ensure you are in d:\p\airpurification\air-health-ai
uvicorn backend.main:app --reload
```
- The API will be available at: `http://localhost:8000`
- API Documentation (Swagger): `http://localhost:8000/docs`

### 2. Start the Frontend
The frontend consists of static files. You can run it in two ways:

**Option A: Simple (Open in Browser)**
- Navigate to `air-health-ai/frontend/`
- Double-click `index.html` to open it in your browser.

**Option B: Using a Dev Server (Recommended for live updates)**
If you have VS Code, use the **Live Server** extension. Or, use Python's built-in server:
```powershell
# In a new terminal window
cd frontend
python -m http.server 5500
```
- Open your browser to: `http://localhost:5500`

---

## 🧪 Testing the Integration

1. **Register/Login**: Use the `index.html` (Registration) or Login page to create an account.
2. **Dashboard**: Once logged in, the dashboard will fetch real-time data from the OpenAQ API.
3. **AI Chatbot**: Navigate to the Health Assistant to interact with the Gemini AI for personalized advice.

## 🛠️ Troubleshooting

- **CORS Errors**: Ensure the backend is running. The FastAPI backend is configured to allow requests from any origin by default.
- **MongoDB Connection**: If the backend fails to start, verify that your `MONGODB_URL` is correct and that your IP is whitelisted in MongoDB Atlas.
- **Port Conflict**: If port 8000 is in use, you can run the backend on a different port:
  ```powershell
  uvicorn backend.main:app --port 8001
  ```
