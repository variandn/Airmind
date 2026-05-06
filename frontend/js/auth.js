// Login Handling
document.getElementById('auth-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const user = document.getElementById('username').value;
    const pass = document.getElementById('password').value;
    const errorEl = document.getElementById('error-msg');

    try {
        await api.login(user, pass);
        window.location.href = "dashboard.html";
    } catch (err) {
        errorEl.textContent = err.message;
    }
});

// Registration Handling
document.getElementById('reg-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const user = document.getElementById('reg-username').value;
    const email = document.getElementById('reg-email').value;
    const pass = document.getElementById('reg-password').value;

    try {
        await api.register(user, email, pass);
        alert("Account initialized! Please login.");
        window.location.reload();
    } catch (err) {
        alert(err.message);
    }
});
