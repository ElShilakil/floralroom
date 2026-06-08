<script setup>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';
import AdminDashboard from './views/admin/AdminDashboard.vue';
import EmployeeDashboard from './views/employee/EmployeeDashboard.vue';

const API_URL = 'http://localhost:5000/api';

// --- SISTEMA DE TRADUCCIÓN ---
const lang = ref(localStorage.getItem('floral_lang') || 'es');
const translations = {
  es: {
    welcome: 'Bienvenido a Floral Room',
    login_title: 'Iniciar Sesión',
    user_placeholder: 'Nombre de Usuario',
    pass_placeholder: 'Contraseña',
    remember_me: 'Recordar perfil',
    btn_enter: 'Entrar',
    btn_back: 'Volver',
    btn_cancel: 'Cancelar',
    setup_pin_title: 'Configurar NIP',
    setup_pin_desc: 'Es tu primera vez. Crea un NIP de 6 dígitos para accesos rápidos.',
    confirm_pin_title: 'Confirmar NIP',
    confirm_pin_desc: 'Vuelve a ingresar tu NIP para confirmarlo.',
    pin_mismatch: 'Los NIPs no coinciden. Inténtalo de nuevo.',
    btn_save: 'GUARDAR',
    profiles_title: 'Perfiles',
    other_user: 'Otro Usuario',
    admin_pass_placeholder: 'Contraseña de Administrador',
    auth_error: 'Usuario o contraseña incorrectos',
    pin_error: 'El NIP debe ser de 6 dígitos',
    cred_error: 'Credencial incorrecta',
    lang_btn: 'EN',
    admin_panel: 'Panel Admin',
    pos_title: 'Floral Room POS',
    logout: 'Cerrar Sesión',
    exit: 'Salir',
    order_current: 'Orden Actual',
    no_products: 'No hay productos',
    total: 'Total',
    pay: 'Cobrar'
  },
  en: {
    welcome: 'Welcome to Floral Room',
    login_title: 'Login',
    user_placeholder: 'Username',
    pass_placeholder: 'Password',
    remember_me: 'Remember profile',
    btn_enter: 'Enter',
    btn_back: 'Back',
    btn_cancel: 'Cancel',
    setup_pin_title: 'Setup PIN',
    setup_pin_desc: 'It\'s your first time. Create a 6-digit PIN for quick access.',
    confirm_pin_title: 'Confirm PIN',
    confirm_pin_desc: 'Enter your PIN again to confirm.',
    pin_mismatch: 'PINs do not match. Please try again.',
    btn_save: 'SAVE',
    profiles_title: 'Profiles',
    other_user: 'Other User',
    admin_pass_placeholder: 'Admin Password',
    auth_error: 'Incorrect username or password',
    pin_error: 'PIN must be 6 digits',
    cred_error: 'Incorrect credential',
    lang_btn: 'ES',
    admin_panel: 'Admin Panel',
    pos_title: 'Floral Room POS',
    logout: 'Logout',
    exit: 'Exit',
    order_current: 'Current Order',
    no_products: 'No products',
    total: 'Total',
    pay: 'Pay'
  }
};

const t = computed(() => translations[lang.value]);

const toggleLang = () => {
  lang.value = lang.value === 'es' ? 'en' : 'es';
  localStorage.setItem('floral_lang', lang.value);
};

// --- ESTADOS Y LÓGICA EXISTENTE ---
const view = ref('profiles');
const currentUser = ref(null);
const savedProfiles = ref([]);
const selectedProfile = ref(null);
const errorMessage = ref('');

const loginUser = ref('');
const loginPass = ref('');
const showInitialPass = ref(false);
const showAdminPass = ref(false);
const rememberMe = ref(true);
const pin = ref('');
const setupPinValue = ref('');
const setupPinConfirmValue = ref('');
const isConfirmingPin = ref(false);
const adminPass = ref('');

onMounted(() => {
  const profiles = localStorage.getItem('floral_profiles');
  if (profiles) {
    savedProfiles.value = JSON.parse(profiles);
  }
  if (savedProfiles.value.length === 0) {
    view.value = 'login';
  }
  window.addEventListener('keydown', handleKeydown);
});

const handleInitialLogin = async () => {
  try {
    errorMessage.value = '';
    const res = await axios.post(`${API_URL}/login/master`, {
      username: loginUser.value,
      password: loginPass.value
    });
    
    const user = res.data;
    selectedProfile.value = user;

    if (user.needs_pin) {
      view.value = 'setup-pin';
      setupPinValue.value = '';
      setupPinConfirmValue.value = '';
      isConfirmingPin.value = false;
    } else {
      finalizeLogin(user);
    }
  } catch (err) {
    errorMessage.value = t.value.auth_error;
  }
};

const handleSetupPin = async () => {
  try {
    await axios.post(`${API_URL}/user/set-pin`, {
      user_id: selectedProfile.value.id,
      pin: setupPinConfirmValue.value
    });
    finalizeLogin(selectedProfile.value);
  } catch (err) {
    errorMessage.value = 'Error';
  }
};

const finalizeLogin = (user) => {
  if (rememberMe.value) {
    if (!savedProfiles.value.find(p => p.id === user.id)) {
      savedProfiles.value.push(user);
      localStorage.setItem('floral_profiles', JSON.stringify(savedProfiles.value));
    }
  }
  view.value = 'profiles';
  loginUser.value = '';
  loginPass.value = '';
};

const selectProfile = (profile) => {
  selectedProfile.value = profile;
  view.value = 'validate';
  pin.value = '';
  adminPass.value = '';
  errorMessage.value = '';
};

const validateProfile = async () => {
  try {
    let endpoint = selectedProfile.value.role === 'admin' ? 'admin' : 'pin';
    let payload = {
      user_id: selectedProfile.value.id,
      [selectedProfile.value.role === 'admin' ? 'password' : 'pin']: pin.value
    };

    const res = await axios.post(`${API_URL}/login/${endpoint}`, payload);
    currentUser.value = res.data.user;
    view.value = 'dashboard';
  } catch (err) {
    errorMessage.value = t.value.cred_error;
    pin.value = ''; // Borrar automáticamente el NIP si es incorrecto
  }
};

const addNumber = (num, target) => {
  errorMessage.value = ''; // Limpiar mensaje de error al teclear
  if (target === 'pin' && pin.value.length < 6) {
    pin.value += num;
    if (pin.value.length === 6) validateProfile();
  }
  if (target === 'setup') {
    if (!isConfirmingPin.value) {
      if (setupPinValue.value.length < 6) {
        setupPinValue.value += num;
        if (setupPinValue.value.length === 6) {
          isConfirmingPin.value = true; // Pasar a fase de confirmación
        }
      }
    } else {
      if (setupPinConfirmValue.value.length < 6) {
        setupPinConfirmValue.value += num;
        if (setupPinConfirmValue.value.length === 6) {
          if (setupPinValue.value === setupPinConfirmValue.value) {
            handleSetupPin(); // NIPs coinciden, guardar
          } else {
            errorMessage.value = t.value.pin_mismatch; // No coinciden
            setupPinValue.value = '';
            setupPinConfirmValue.value = '';
            isConfirmingPin.value = false;
          }
        }
      }
    }
  }
};

const backspaceInput = (target) => {
  errorMessage.value = '';
  if (target === 'pin') {
    pin.value = pin.value.slice(0, -1);
  } else if (target === 'setup') {
    if (isConfirmingPin.value) {
      setupPinConfirmValue.value = setupPinConfirmValue.value.slice(0, -1);
    } else {
      setupPinValue.value = setupPinValue.value.slice(0, -1);
    }
  }
};

const handleKeydown = (e) => {
  if (view.value !== 'validate' && view.value !== 'setup-pin') return;
  const target = view.value === 'validate' ? 'pin' : 'setup';
  if (e.key >= '0' && e.key <= '9') {
    addNumber(e.key, target);
  } else if (e.key === 'Backspace') {
    errorMessage.value = '';
    if (target === 'pin') pin.value = pin.value.slice(0, -1);
    else {
      if (isConfirmingPin.value) setupPinConfirmValue.value = setupPinConfirmValue.value.slice(0, -1);
      else setupPinValue.value = setupPinValue.value.slice(0, -1);
    }
  }
};

const logoutActiveUser = () => {
  currentUser.value = null;
  view.value = 'profiles';
};

const logout = () => {
  selectedProfile.value = null;
  view.value = 'profiles';
};

const removeProfile = (id) => {
  savedProfiles.value = savedProfiles.value.filter(p => p.id !== id);
  localStorage.setItem('floral_profiles', JSON.stringify(savedProfiles.value));
  if (savedProfiles.value.length === 0) view.value = 'login';
};
</script>

<template>
  <div class="app-wrapper">
    <!-- Cambiador de Idioma -->
    <button class="lang-switcher" @click="toggleLang" v-if="view !== 'dashboard'">
      {{ t.lang_btn }}
    </button>

    <!-- VISTAS DE AUTENTICACIÓN -->
    <div class="container" v-if="view !== 'dashboard'">
      <div class="logo-wrapper">
        <img src="./assets/logo.png" alt="Floral Room Logo" class="main-logo" @error="(e) => e.target.style.display='none'" />
      </div>
      <h1 class="brand">Floral Room</h1>

      <div v-if="view === 'login'" class="card">
        <h2>{{ t.login_title }}</h2>
        <div class="form-group">
          <input v-model="loginUser" type="text" :placeholder="t.user_placeholder" />
          <div class="password-wrapper">
            <input v-model="loginPass" :type="showInitialPass ? 'text' : 'password'" :placeholder="t.pass_placeholder" />
            <button class="toggle-eye" @click="showInitialPass = !showInitialPass">
              <svg v-if="!showInitialPass" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
              <svg v-else xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" x2="22" y1="2" y2="22"/></svg>
            </button>
          </div>
          <label class="checkbox-container">
            <input type="checkbox" v-model="rememberMe" /> {{ t.remember_me }}
          </label>
          <button @click="handleInitialLogin">{{ t.btn_enter }}</button>
        </div>
        <button class="btn-cancel-text" v-if="savedProfiles.length > 0" @click="view = 'profiles'">{{ t.btn_back }}</button>
        <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
      </div>

      <div v-if="view === 'setup-pin'" class="card">
        <h2>{{ isConfirmingPin ? t.confirm_pin_title : t.setup_pin_title }}</h2>
        <p>{{ isConfirmingPin ? t.confirm_pin_desc : t.setup_pin_desc }}</p>
        <div class="pin-display">
          <span v-for="i in 6" :key="i" class="dot" :class="{ filled: (isConfirmingPin ? setupPinConfirmValue.length : setupPinValue.length) >= i }"></span>
        </div>
        <div class="numpad">
          <button v-for="n in 9" :key="n" @click="addNumber(n.toString(), 'setup')">{{ n }}</button>
          <div class="empty-btn"></div>
          <button @click="addNumber('0', 'setup')">0</button>
          <button class="btn-backspace" @click="backspaceInput('setup')">⌫</button>
        </div>
        <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
      </div>

      <div v-if="view === 'profiles' && savedProfiles.length > 0" class="profiles-grid">
        <div v-for="p in savedProfiles" :key="p.id" class="profile-card" @click="selectProfile(p)">
          <div class="avatar">{{ p.initials }}</div>
          <div class="name">{{ p.username }}</div>
          <button class="btn-remove-elegant" @click.stop="removeProfile(p.id)">
            <span>&times;</span>
          </button>
        </div>
        <div class="profile-card add-new" @click="view = 'login'">
          <div class="avatar">+</div>
        </div>
      </div>

      <div v-if="view === 'validate'" class="card">
        <button class="btn-back" @click="logout">← {{ t.btn_back }}</button>
        <div class="avatar">{{ selectedProfile.initials }}</div>
        <h2>{{ selectedProfile.username }}</h2>
        
        <div class="numpad-container">
          <!-- Los 6 circulitos fijos como único método de entrada -->
          <div class="pin-display">
            <span v-for="i in 6" :key="i" class="dot" :class="{ filled: pin.length >= i }"></span>
          </div>

          <div class="numpad">
            <button v-for="n in 9" :key="n" @click="addNumber(n.toString(), 'pin')">{{ n }}</button>
            <div class="empty-btn"></div>
            <button @click="addNumber('0', 'pin')">0</button>
            <button class="btn-backspace" @click="backspaceInput('pin')">⌫</button>
          </div>
        </div>

        <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
      </div>

      <!-- FOOTER BRANDING -->
      <footer class="auth-footer">
        <p class="tagline">"Bouquets hechos con amor"</p>
        <p class="services">Local • Stand • Venta Online</p>
        <div class="social-links">
          <a href="https://www.instagram.com/_floralroom_/" target="_blank" rel="noopener noreferrer">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 4px; vertical-align: text-bottom;"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>Instagram
          </a>
          <span class="divider">|</span>
          <a href="https://www.google.com/maps?q=Floral+Room,+Av.+Gral.+Emiliano+Zapata+928,+Amp+Reforma,+22710+Playas+de+Rosarito,+B.C.&ftid=0x80d931002ad3da87:0xd37f0eee6c90a7ec&entry=gps&lucs=,94284490,94224825,94227247,94227248,94231188,47071704,47069508,94218641,94282134,94203019,47084304&g_ep=CAISEjI1LjMxLjAuNzg4MTIyNzc1MBgAINeCAypjLDk0Mjg0NDkwLDk0MjI0ODI1LDk0MjI3MjQ3LDk0MjI3MjQ4LDk0MjMxMTg4LDQ3MDcxNzA0LDQ3MDY5NTA4LDk0MjE4NjQxLDk0MjgyMTM0LDk0MjAzMDE5LDQ3MDg0MzA0QgJNWA%3D%3D&skid=197cb6de-e700-41e7-85cd-5e3514680958&g_st=ipc" target="_blank" rel="noopener noreferrer">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 4px; vertical-align: text-bottom;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>Ubicación
          </a>
        </div>
      </footer>
    </div>

    <!-- VISTAS DE DASHBOARD -->
    <template v-else>
      <AdminDashboard 
        v-if="currentUser.role === 'admin'" 
        :user="currentUser" 
        :t="t"
        @logout="logoutActiveUser" 
      />
      <EmployeeDashboard 
        v-else 
        :user="currentUser" 
        :t="t"
        @logout="logoutActiveUser" 
      />
    </template>
  </div>
</template>

<style scoped>
.app-wrapper { width: 100vw; height: 100vh; display: flex; justify-content: center; align-items: center; background: var(--color-bg-main); position: relative; }
.lang-switcher { position: absolute; top: 20px; right: 20px; background: var(--color-bg-sec); border: 1px solid var(--color-accent); padding: 8px 15px; border-radius: 20px; cursor: pointer; font-weight: bold; color: var(--color-text-main); }
.container { max-width: 600px; width: 100%; padding: 20px; text-align: center; }
.brand { font-size: 3rem; margin-bottom: 2rem; color: var(--color-text-main); }
.logo-wrapper { margin-bottom: 1rem; display: flex; justify-content: center; }
.main-logo { max-width: 150px; height: auto; }
.card { background: var(--color-bg-sec); padding: 2.5rem; border-radius: 20px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); position: relative; }
.form-group { display: flex; flex-direction: column; gap: 20px; }

.password-wrapper { position: relative; display: flex; align-items: center; width: 100%; }
.password-wrapper input { width: 100%; padding-right: 45px; box-sizing: border-box; }
.toggle-eye { position: absolute; right: 5px; top: 50%; transform: translateY(-50%); background: none; border: none; cursor: pointer; font-size: 1.2rem; padding: 10px; opacity: 0.7; }

.pin-display { display: flex; justify-content: center; gap: 15px; padding: 25px; align-items: center; }
.dot { width: 18px; height: 18px; border: 2px solid var(--color-accent); border-radius: 50%; }
.dot.filled { background-color: var(--color-accent); }
.numpad { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-top: 25px; }
.numpad button { height: 75px; font-size: 1.8rem; border-radius: 15px; background: var(--color-bg-main); color: var(--color-text-main); border: none; cursor: pointer; }
.numpad .btn-backspace { background: transparent; color: var(--color-accent); font-size: 2rem; }
.empty-btn { height: 75px; visibility: hidden; pointer-events: none; }

.profiles-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 25px; }
.profile-card { background: var(--color-bg-sec); padding: 25px; border-radius: 18px; cursor: pointer; position: relative; transition: transform 0.2s; }
.profile-card:hover { transform: translateY(-5px); }
.btn-remove-elegant { position: absolute; top: -8px; right: -8px; width: 26px; height: 26px; background: #4A312A; color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; border: 2px solid #E6DBD3; cursor: pointer; opacity: 0; transition: all 0.3s; }
.profile-card:hover .btn-remove-elegant { opacity: 1; }

.avatar { width: 80px; height: 80px; background: var(--color-accent); color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.8rem; margin: 0 auto 15px; }
.error { color: #d32f2f; margin-top: 1.5rem; }
.btn-back { position: absolute; top: 15px; left: 15px; background: none; color: var(--color-text-main); border: none; cursor: pointer; }
.btn-cancel-text { background: none; color: var(--color-text-main); margin-top: 15px; text-decoration: underline; border: none; cursor: pointer; }
.checkbox-container { display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 0.9rem; }

/* Footer Branding */
.auth-footer { margin-top: 3rem; color: var(--color-text-main); opacity: 0.9; }
.tagline { font-style: italic; font-size: 1.2rem; margin-bottom: 0.5rem; font-weight: 500; color: var(--color-accent); }
.services { font-size: 0.9rem; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 1.5rem; }
.social-links { display: flex; justify-content: center; align-items: center; gap: 10px; }
.social-links a { color: var(--color-text-main); text-decoration: none; font-weight: bold; font-size: 0.95rem; transition: color 0.2s; }
.social-links a:hover { color: var(--color-accent); }
.social-links .divider { color: var(--color-accent); opacity: 0.5; }
</style>