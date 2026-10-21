import { auth } from './firebase.js';
import { onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.8.1/firebase-auth.js";

onAuthStateChanged(auth, (user) => {
    const authLinks = document.querySelector('.auth-links');
    if (!authLinks) return; 

    if (user) {
        const displayName = user.email.split('@')[0];
        authLinks.innerHTML = `
            <span style="color: #42e27b; font-size: 13px; font-weight: 600; display: flex; align-items: center; gap: 6px;">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>
                ${displayName}
            </span>
            <a href="#" id="logout-btn" style="color: #ff6464; font-weight: 700;">Logout</a>
        `;

        document.getElementById('logout-btn').addEventListener('click', async (e) => {
            e.preventDefault();
            await signOut(auth);
            window.location.href = "login.html"; 
        });
    } else {
        authLinks.innerHTML = `
            <a href="login.html" style="color: #8999a8;">Login</a>
            <a href="register.html" class="signup-btn">Sign Up</a>
        `;
    }
});