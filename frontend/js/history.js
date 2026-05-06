document.addEventListener('DOMContentLoaded', async () => {
    // Check Auth
    if (!localStorage.getItem('token')) {
        window.location.href = "index.html";
        return;
    }

    await loadHistory();
});

async function loadHistory() {
    const loading = document.getElementById('loading-state');
    const container = document.getElementById('table-container');
    const empty = document.getElementById('empty-state');
    const tbody = document.getElementById('history-body');

    try {
        const history = await api.get('/air-quality/history?limit=100');
        
        loading.style.display = 'none';

        if (!history || history.length === 0) {
            empty.style.display = 'block';
            return;
        }

        container.style.display = 'block';
        tbody.innerHTML = '';

        history.forEach(item => {
            const date = new Date(item.timestamp).toLocaleString();
            const status = getStatus(item.pm25);
            
            const row = `
                <tr>
                    <td class="mono-small">${date}</td>
                    <td><span class="accent">${item.device_id.split('_').pop()}</span></td>
                    <td class="mono">${item.pm25.toFixed(1)} <small>ug/m3</small></td>
                    <td class="mono">${Math.round(item.co2)} <small>ppm</small></td>
                    <td class="mono-small">${item.temperature.toFixed(1)}°C / ${Math.round(item.humidity)}%</td>
                    <td><span class="badge-small ${status.class}">${status.label}</span></td>
                </tr>
            `;
            tbody.innerHTML += row;
        });

    } catch (err) {
        loading.innerHTML = `<p style="color: var(--danger)">Error: ${err.message}</p>`;
    }
}

function getStatus(pm25) {
    if (pm25 <= 12) return { label: 'Excellent', class: 'bg-success' };
    if (pm25 <= 35) return { label: 'Moderate', class: 'bg-warning' };
    return { label: 'Critical', class: 'bg-danger' };
}
