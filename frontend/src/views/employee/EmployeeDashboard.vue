<template>
  <div class="dashboard employee-dashboard">
    <header class="top-bar">
      <div class="user-info">
        <span class="avatar-small">{{ user.initials }}</span>
        <span>{{ user.username }}</span>
      </div>
      <div class="brand-small">{{ t.pos_title }}</div>
      <button class="btn-exit" @click="$emit('logout')">{{ t.exit }}</button>
    </header>
    
    <div class="pos-container">
      <aside class="cart-section">
        <h3>{{ t.order_current }}</h3>
        <div class="empty-cart">{{ t.no_products }}</div>
        <div class="cart-totals">
          <div class="total-row"><span>{{ t.total }}:</span> <span>$0.00</span></div>
          <button class="btn-pay" disabled>{{ t.pay }}</button>
        </div>
      </aside>
      
      <main class="catalog-section">
        <div class="categories-nav">
          <button class="active">{{ translations[lang].all }}</button>
          <button>{{ translations[lang].bouquets }}</button>
          <button>{{ translations[lang].individuals }}</button>
          <button>{{ translations[lang].arrangements }}</button>
        </div>
        <div class="product-grid">
          <p class="placeholder">{{ translations[lang].select_cat }}</p>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
const props = defineProps(['user', 't']);
defineEmits(['logout']);

const lang = computed(() => props.t.lang_btn === 'EN' ? 'es' : 'en');

const translations = {
  es: {
    all: 'Todos',
    bouquets: 'Ramos',
    individuals: 'Individuales',
    arrangements: 'Arreglos',
    select_cat: 'Selecciona una categoría para empezar'
  },
  en: {
    all: 'All',
    bouquets: 'Bouquets',
    individuals: 'Individuals',
    arrangements: 'Arrangements',
    select_cat: 'Select a category to start'
  }
};
</script>

<style scoped>
.employee-dashboard { height: 100vh; display: flex; flex-direction: column; background: var(--color-bg-main); }
.top-bar { 
  background: var(--color-bg-sec); padding: 1rem 2rem; display: flex; 
  justify-content: space-between; align-items: center; border-bottom: 1px solid var(--color-accent);
}
.pos-container { flex-grow: 1; display: flex; overflow: hidden; }
.cart-section { 
  width: 350px; background: white; padding: 1.5rem; display: flex; 
  flex-direction: column; border-right: 1px solid var(--color-accent);
}
.catalog-section { flex-grow: 1; padding: 1.5rem; overflow-y: auto; }
.avatar-small { 
  background: var(--color-accent); color: white; padding: 5px 10px; 
  border-radius: 50%; margin-right: 10px; font-weight: bold; 
}
.btn-pay { width: 100%; margin-top: 1rem; font-weight: bold; font-size: 1.2rem; }
.categories-nav { display: flex; gap: 1rem; margin-bottom: 2rem; }
.categories-nav button { background: white; color: var(--color-text-main); border: 1px solid var(--color-accent); padding: 0.5rem 1.5rem; cursor: pointer; border-radius: 8px; }
.categories-nav button.active { background: var(--color-accent); color: white; }
.btn-exit { background: #4A312A; color: white; border: none; padding: 8px 15px; border-radius: 8px; cursor: pointer; }
.cart-totals { margin-top: auto; padding-top: 1rem; border-top: 1px solid #eee; }
.total-row { display: flex; justify-content: space-between; font-size: 1.5rem; font-weight: bold; color: var(--color-text-main); }
</style>
