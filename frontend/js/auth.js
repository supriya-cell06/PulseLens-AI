const tabLogin = document.getElementById('tabLogin');
const tabRegister = document.getElementById('tabRegister');
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');
const authError = document.getElementById('authError');
const authSuccess = document.getElementById('authSuccess');
const demoFillBtn = document.getElementById('demoFillBtn');

(async function checkExistingSession() {
  const token = localStorage.getItem('pulselens_token');
  if (!token) return;
  try {
    const res = await fetch('/api/auth/me', {
      headers: { Authorization: `Bearer ${token}` }
    });
    if (res.ok) {
      window.location.href = '/';
    } else {
      localStorage.removeItem('pulselens_token');
    }
  } catch (e) {}
})();

function showError(msg) {
  authSuccess.style.display = 'none';
  authError.textContent = msg;
  authError.style.display = 'block';
}

function showSuccess(msg) {
  authError.style.display = 'none';
  authSuccess.textContent = msg;
  authSuccess.style.display = 'block';
}

function clearAlerts() {
  authError.style.display = 'none';
  authSuccess.style.display = 'none';
}

tabLogin.addEventListener('click', () => {
  clearAlerts();
  tabLogin.classList.add('active');
  tabRegister.classList.remove('active');
  loginForm.style.display = 'flex';
  registerForm.style.display = 'none';
});

tabRegister.addEventListener('click', () => {
  clearAlerts();
  tabRegister.classList.add('active');
  tabLogin.classList.remove('active');
  registerForm.style.display = 'flex';
  loginForm.style.display = 'none';
});

demoFillBtn.addEventListener('click', () => {
  document.getElementById('loginEmail').value = 'demo@pulselens.ai';
  document.getElementById('loginPassword').value = 'demo1234';
  loginForm.dispatchEvent(new Event('submit'));
});

loginForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  clearAlerts();
  const btn = document.getElementById('loginSubmitBtn');
  btn.disabled = true;
  btn.textContent = 'Signing in...';

  try {
    const res = await fetch('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: document.getElementById('loginEmail').value.trim(),
        password: document.getElementById('loginPassword').value
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Login failed');

    localStorage.setItem('pulselens_token', data.access_token);
    localStorage.setItem('pulselens_user', JSON.stringify(data.user));
    showSuccess('Signed in! Redirecting to dashboard...');
    setTimeout(() => { window.location.href = '/'; }, 350);
  } catch (err) {
    showError(err.message);
    btn.disabled = false;
    btn.textContent = 'Sign In to Dashboard';
  }
});

registerForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  clearAlerts();
  const btn = document.getElementById('regSubmitBtn');
  btn.disabled = true;
  btn.textContent = 'Creating account...';

  try {
    const res = await fetch('/api/auth/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        full_name: document.getElementById('regName').value.trim(),
        email: document.getElementById('regEmail').value.trim(),
        password: document.getElementById('regPassword').value
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Registration failed');

    localStorage.setItem('pulselens_token', data.access_token);
    localStorage.setItem('pulselens_user', JSON.stringify(data.user));
    showSuccess('Account created! Redirecting to dashboard...');
    setTimeout(() => { window.location.href = '/'; }, 350);
  } catch (err) {
    showError(err.message);
    btn.disabled = false;
    btn.textContent = 'Create Account & Continue';
  }
});
