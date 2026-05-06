document.addEventListener('DOMContentLoaded', async () => {
    // Check Auth
    if (!localStorage.getItem('token')) {
        window.location.href = "index.html";
        return;
    }

    try {
        const user = await api.get('/auth/me');
        
        document.getElementById('display-username').textContent = user.username;
        document.getElementById('display-email').textContent = user.email;
        document.getElementById('user-avatar').textContent = user.username.charAt(0).toUpperCase();
        
        // Use a default date if createdAt is missing, or format it
        const date = user.created_at ? new Date(user.created_at).toLocaleDateString() : new Date().toLocaleDateString();
        document.getElementById('created-at').textContent = date;

    } catch (err) {
        console.error("Profile fetch failed:", err);
        alert("Session expired. Please login again.");
        api.logout();
    }
});
