<!-- src/views/Accessories.vue -->
<template>
  <div class="container">
    <div class="page-header">
      <h2>Accesorios</h2>
      <button class="btn" @click="toggleAdd = !toggleAdd">➕ Nuevo accesorio</button>
    </div>

    <div v-if="toggleAdd" class="card">
      <form @submit.prevent="addAcc">
        <input v-model="acc.name" placeholder="Nombre" required />
        <textarea v-model="acc.description" placeholder="Descripción"></textarea>
        <input v-model.number="acc.price" type="number" placeholder="Precio" />
        <input v-model.number="acc.stock" type="number" placeholder="Stock" />
        <button class="btn">Guardar</button>
      </form>
    </div>

    <div class="grid">
      <div v-for="a in accessories" :key="a.id" class="card">
        <h4>{{ a.name }}</h4>
        <p>{{ a.description }}</p>
        <p>$ {{ a.price }} • stock: {{ a.stock }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api';
export default {
  data(){ return {
    accessories: [], toggleAdd:false, acc:{ name:'', description:'', price:0, stock:0 }
  }},
  methods:{
    async fetch(){ const res = await api.get('accessories/'); this.accessories = res.data; },
    async addAcc(){ try{ await api.post('accessories/', this.acc); this.acc = { name:'', description:'', price:0, stock:0 }; this.fetch(); }catch(e){console.error(e);alert('Error');} }
  },
  mounted(){ this.fetch(); }
};
</script>

<style scoped>
.container{ max-width:1100px; margin:24px auto; padding:12px; }
.grid{ display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:12px; }
.card{ background:#fff; padding:12px; border-radius:8px; box-shadow:0 2px 6px rgba(0,0,0,.06); }
</style>
