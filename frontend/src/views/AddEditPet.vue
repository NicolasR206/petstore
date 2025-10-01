<!-- src/views/AddEditPet.vue -->
<template>
  <div class="container">
    <h2>{{ isEdit ? 'Editar' : 'Agregar' }} Mascota</h2>
    <form class="form" @submit.prevent="save">
      <label>Nombre<input v-model="form.name" required /></label>
      <label>Especie
        <select v-model="form.species" required>
          <option value="dog">Perro</option>
          <option value="cat">Gato</option>
          <option value="bird">Ave</option>
          <option value="other">Otro</option>
        </select>
      </label>
      <label>Edad<input v-model.number="form.age" type="number" min="0" required /></label>
      <label>Precio<input v-model.number="form.price" type="number" min="0" step="0.01" /></label>
      <label>Descripción<textarea v-model="form.description" /></label>
      <label><input type="checkbox" v-model="form.available" /> Disponible</label>

      <div class="actions">
        <button type="submit" class="btn">{{ isEdit ? 'Actualizar' : 'Crear' }}</button>
        <router-link to="/pets" class="btn ghost">Cancelar</router-link>
      </div>
    </form>
  </div>
</template>

<script>
import api from '../api';
export default {
  props:['id'],
  data(){ return {
    form:{ name:'', species:'dog', age:0, price:0, description:'', available:true },
    isEdit:false
  }},
  async mounted(){
    const id = this.$route.params.id;
    if(id){
      this.isEdit = true;
      try{
        const res = await api.get(`pets/${id}/`);
        this.form = res.data;
      }catch(e){ console.error(e); alert('Error cargando mascota'); }
    }
  },
  methods:{
    async save(){
      try{
        if(this.isEdit){
          await api.put(`pets/${this.$route.params.id}/`, this.form);
          alert('Mascota actualizada');
        } else {
          await api.post('pets/', this.form);
          alert('Mascota creada');
        }
        this.$router.push('/pets');
      }catch(e){ console.error(e); alert('Error guardando'); }
    }
  }
};
</script>

<style scoped>
.container{ max-width:700px; margin:24px auto; padding:14px; }
.form label{ display:block; margin-bottom:12px; }
.form input, .form textarea, .form select{ width:100%; padding:8px; border-radius:6px; border:1px solid #e2e8f0; }
.actions{ display:flex; gap:8px; margin-top:12px; }
.btn{ background:#2b6cb0; color:#fff; padding:8px 12px; border-radius:8px; text-decoration:none; }
.btn.ghost{ background:transparent; border:1px solid #cbd5e0; color:#2d3748; }
</style>
