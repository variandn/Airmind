import google.generativeai as genai
from ..config import get_settings
from ..services.health import calculate_health_score

settings = get_settings()

class ChatbotService:
    # ... previous KNOWLEDGE_BASE remains for fallback
    KNOWLEDGE_BASE = {
        "pm25": {"risks": "Fine particles can enter the bloodstream, causing heart and lung issues.", "symptoms": ["cough", "wheeze", "shortness of breath"]},
        "co2": {"risks": "High CO2 leads to cognitive decline and headaches.", "symptoms": ["headache", "sleepy", "tired", "focus"]}
    }

    @classmethod
    async def get_response(cls, message: str, current_data: dict):
        # 1. Check if Gemini is configured
        api_key = settings.GEMINI_API_KEY if hasattr(settings, 'GEMINI_API_KEY') else None
        
        if api_key and api_key != "your_gemini_api_key":
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-pro')
                
                # Create a strict context-aware prompt
                pm25 = current_data.get("pm25", 0)
                co2 = current_data.get("co2", 400)
                hum = current_data.get("humidity", 50)
                location = current_data.get("city", "Kampala, Uganda")
                
                prompt = f"""
                You are an Air-Health AI Expert for {location}.
                CURRENT ENVIRONMENT DATA:
                - PM2.5: {pm25} ug/m3
                - CO2: {co2} ppm
                - Humidity: {hum}%
                
                USER QUESTION: "{message}"
                
                INSTRUCTIONS:
                1. Answer the user's question based on the CURRENT ENVIRONMENT DATA above.
                2. Use your internet knowledge to provide scientific health facts, but relate them strictly to these levels.
                3. If the user mentions symptoms, explain if these specific levels could be the cause.
                4. Be concise, professional, and actionable.
                """
                
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"Gemini API Error: {e}")
                # Fallback to rule-based if API fails

        # 2. Rule-Based Fallback (Previous Logic)
        msg = message.lower()
        # ... (rest of the previous threshold logic)
        return f"I'm currently running in local mode. Your PM2.5 is {current_data.get('pm25', 0)}. Please provide a Gemini API Key to enable internet-scale reasoning."
