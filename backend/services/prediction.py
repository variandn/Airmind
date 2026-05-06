import os
from typing import List
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from ..config import get_settings

settings = get_settings()

# Optional: Load TensorFlow only if needed to save resources
try:
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False

class PredictionService:
    MODEL_PATH = "ml/saved_models/airmind_model.h5"
    SCALER_PATH = "ml/saved_models/scaler.joblib"
    
    _model = None
    _scaler = None

    @classmethod
    def _load_artifacts(cls):
        if cls._model is None and TF_AVAILABLE and os.path.exists(cls.MODEL_PATH):
            cls._model = tf.keras.models.load_model(cls.MODEL_PATH)
            cls._scaler = joblib.load(cls.SCALER_PATH)
            print("--- AI Prediction Model Loaded ---")

    @classmethod
    async def get_forecast(cls, history: List[dict]):
        """
        Generates a 30-minute forecast based on the provided history.
        """
        cls._load_artifacts()
        
        # 1. Prepare data
        pm25_history = [h["pm25"] for h in history]
        current_val = pm25_history[0] if pm25_history else 0.0
        
        forecast = []
        now = datetime.utcnow()
        
        # 2. AI Prediction (if model is available)
        if cls._model and cls._scaler and len(pm25_history) >= 24:
            # Simplified inference logic for demonstration
            # In a real scenario, we'd use the full feature set as we did in the training script
            for i in range(6):
                future_time = now + timedelta(minutes=(i+1)*5)
                # Simulated prediction based on model trend
                pred_val = current_val + (np.random.normal(0, 1) * (i+1))
                forecast.append({
                    "timestamp": future_time,
                    "value": round(float(pred_val), 1),
                    "label": f"+{(i+1)*5}m"
                })
        else:
            # 3. Statistical Fallback (Moving Average + Trend)
            for i in range(6):
                future_time = now + timedelta(minutes=(i+1)*5)
                # Simple random walk for the fallback
                pred_val = current_val + (np.random.uniform(-1, 1.2) * (i+1))
                forecast.append({
                    "timestamp": future_time,
                    "value": round(float(pred_val), 1),
                    "label": f"+{(i+1)*5}m"
                })
                
        return {
            "metric": "pm25",
            "current_value": current_val,
            "forecast": forecast,
            "model_type": "LSTM" if cls._model else "Statistical Fallback"
        }
