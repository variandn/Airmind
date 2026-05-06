let forecastChart = null;

// Initialize Dashboard
document.addEventListener('DOMContentLoaded', () => {
    // Check Auth
    if (!localStorage.getItem('token')) {
        window.location.href = "index.html";
        return;
    }

    initChart();
    refreshData();
    setInterval(refreshData, 30000); // Poll every 30s
});

async function refreshData() {
    try {
        const [aq, health, forecast] = await Promise.all([
            api.get('/air-quality/current'),
            api.get('/health/'),
            api.get('/predictions/pm25')
        ]);

        updateMetrics(aq);
        updateHealth(health);
        updateChart(forecast);
        
        // Trigger predictive alerts if needed
        if (typeof checkPredictions === 'function') {
            checkPredictions(forecast);
        }
    } catch (err) {
        console.error("Dashboard refresh failed:", err);
    }
}

function updateMetrics(data) {
    document.getElementById('pm25-val').textContent = data.pm25.toFixed(1);
    document.getElementById('co2-val').textContent = Math.round(data.co2);
    document.getElementById('hum-val').textContent = Math.round(data.humidity) + '%';

    // Update Progress Bars (simulated ranges)
    document.getElementById('pm25-bar').style.width = Math.min(data.pm25 * 2, 100) + '%';
    document.getElementById('co2-bar').style.width = Math.min((data.co2 - 400) / 10, 100) + '%';
    document.getElementById('hum-bar').style.width = data.humidity + '%';
}

function updateHealth(data) {
    const scoreEl = document.getElementById('health-score');
    scoreEl.textContent = data.score;
    document.getElementById('health-status').textContent = data.status;
    document.getElementById('recommendation-content').innerHTML = `<p>${data.recommendation}</p>`;
    
    document.getElementById('pm25-impact').textContent = data.pm25_impact + '%';
    document.getElementById('co2-impact').textContent = data.co2_impact + '%';

    // Dynamic Color
    if (data.score > 80) scoreEl.style.color = 'var(--success)';
    else if (data.score > 50) scoreEl.style.color = 'var(--warning)';
    else scoreEl.style.color = 'var(--danger)';
}

async function syncData() {
    try {
        const city = prompt("Enter city to sync:", "Kampala");
        if (!city) return;
        
        await api.post(`/air-quality/sync-online?city=${city}`, {});
        document.getElementById('sync-location').textContent = `${city}, UG`;
        alert(`Successfully synced data for ${city}`);
        refreshData();
    } catch (err) {
        alert("Sync failed: " + err.message);
    }
}

function initChart() {
    const ctx = document.getElementById('forecastChart').getContext('2d');
    forecastChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'PM2.5 Prediction',
                data: [],
                borderColor: '#00e5ff',
                backgroundColor: 'rgba(0, 229, 255, 0.1)',
                borderWidth: 2,
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: false, grid: { color: 'rgba(255,255,255,0.05)' } },
                x: { grid: { display: false } }
            },
            plugins: { legend: { display: false } }
        }
    });
}

function updateChart(data) {
    forecastChart.data.labels = data.forecast.map(i => i.label);
    forecastChart.data.datasets[0].data = data.forecast.map(i => i.value);
    forecastChart.update();
}
