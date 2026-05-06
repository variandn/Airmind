def calculate_health_score(pm25: float, co2: float, humidity: float):
    score = 100
    
    # PM2.5 Impact (Heavy penalty)
    if pm25 > 12:
        penalty = (pm25 - 12) * 2
        score -= penalty
        pm25_impact = round(penalty)
    else:
        pm25_impact = 0
        
    # CO2 Impact
    if co2 > 800:
        penalty = (co2 - 800) / 10
        score -= penalty
        co2_impact = round(penalty)
    else:
        co2_impact = 0
        
    # Humidity Impact
    if humidity < 30 or humidity > 65:
        score -= 10
        
    # Final Score Normalization
    score = max(0, min(100, round(score)))
    
    # Status and Recommendations
    if score >= 90:
        status = "Excellent"
        rec = "Air quality is perfect. Ideal for all activities."
    elif score >= 70:
        status = "Good"
        rec = "Air is clean. Consider a quick ventilation to maintain levels."
    elif score >= 50:
        status = "Fair"
        rec = "Minor pollutants detected. Sensitive individuals should stay indoors."
    elif score >= 30:
        status = "Poor"
        rec = "High pollution levels. Use an air purifier and keep windows closed."
    else:
        status = "Critical"
        rec = "Hazardous air quality! Avoid any physical exertion and use filtration immediately."
        
    return {
        "score": score,
        "status": status,
        "recommendation": rec,
        "pm25_impact": pm25_impact,
        "co2_impact": co2_impact
    }
