<template>
  <div class="dashboard admin-dashboard">
    <nav class="sidebar">
      <div class="nav-header">
        <h3>{{ t.admin_panel }}</h3>
        <p>{{ user.username }}</p>
      </div>
      <ul class="nav-links">
        <li class="active">📊 {{ translations[lang].summary }}</li>
        <li>🌸 {{ translations[lang].inventory }}</li>
        <li>💰 {{ translations[lang].sales }}</li>
        <li>👥 {{ translations[lang].staff }}</li>
      </ul>
      <button class="btn-logout" @click="$emit('logout')">{{ t.logout }}</button>
    </nav>
    <main class="content">
      <header>
        <h1>{{ translations[lang].welcome_user }}, {{ user.username.split('.')[0] }}</h1>
      </header>
      <div class="stats-grid">
        <div class="stat-card">{{ translations[lang].sales_today }}: $0.00</div>
        <div class="stat-card">{{ translations[lang].pending_orders }}: 0</div>
        <div class="stat-card">{{ translations[lang].low_stock }}: 0</div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { computed } from 'vue';
const props = defineProps(['user', 't']);
defineEmits(['logout']);

const lang = computed(() => props.t.lang_btn === 'EN' ? 'es' : 'en');

const translations = {
  es: {
    summary: 'Resumen',
    inventory: 'Inventario',
    sales: 'Ventas',
    staff: 'Personal',
    welcome_user: 'Bienvenida',
    sales_today: 'Ventas Hoy',
    pending_orders: 'Pedidos Pendientes',
    low_stock: 'Stock Bajo'
  },
  en: {
    summary: 'Summary',
    inventory: 'Inventory',
    sales: 'Sales',
    staff: 'Staff',
    welcome_user: 'Welcome',
    sales_today: 'Sales Today',
    pending_orders: 'Pending Orders',
    low_stock: 'Low Stock'
  }
};
</script>

<style scoped>
.dashboard { display: flex; width: 100vw; height: 100vh; background: var(--color-bg-main); }
.sidebar { 
  width: 250px; background: var(--color-bg-sec); padding: 2rem; 
  display: flex; flex-direction: column; border-right: 1px solid var(--color-accent);
}
.nav-links { list-style: none; padding: 0; margin: 2rem 0; flex-grow: 1; }
.nav-links li { padding: 1rem; cursor: pointer; border-radius: 8px; margin-bottom: 0.5rem; color: var(--color-text-main); }
.nav-links li.active { background: var(--color-accent); color: white; }
.content { flex-grow: 1; padding: 3rem; }
.stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; margin-top: 2rem; }
.stat-card { background: var(--color-bg-sec); padding: 2rem; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); color: var(--color-text-main); }
.btn-logout { background: #4A312A; color: white; margin-top: auto; padding: 12px; border-radius: 8px; border: none; cursor: pointer; }
</style>
