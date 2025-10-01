<!-- src/views/Pets.vue -->
<template>
  <div class="page container">
    <div class="page-header">
      <h2>Mascotas</h2>
      <router-link to="/pets/add" class="btn">➕ Añadir Mascota</router-link>
    </div>

    <section v-if="loading" class="center">Cargando...</section>
    <section v-else>
      <div v-if="pets.length===0" class="empty">No hay mascotas registradas.</div>

      <div class="grid">
        <PetCard v-for="p in pets" :key="p.id" :pet="p"
          @edit="goEdit"
          @delete="confirmDelete"
          @assign="openAssignAction" />
      </div>
    </section>

    <!-- Modal asignar acción -->
    <div v-if="showAssignModal" class="overlay">
      <div class="modal">
        <h3>Asignar acción a {{ currentPet.name }}</h3>
        <form @submit.prevent="submitAssign">
          <input v-model="actionType" placeholder="Acción (ej: Baño)" required />
          <input v-model="scheduled_at" type="datetime-local" />
          <textarea v-model="notes" placeholder="Notas (opcional)"></textarea>
          <div class="modal-actions">
            <button type="submit" class="btn">Asignar</button>
            <button @click.prevent="closeAssign" class="btn ghost">Cancelar</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api';
import PetCard from '../components/PetCard.vue';
export default {
  components:{ PetCard },
  data(){ return {
    pets: [], loading: true,
    showAssignModal:false, currentPet:null,
    actionType:'', notes:'', scheduled_at:null
  }},
  methods:{
    async fetchPets(){
  this.loading = true;
  try {
    const res = await api.get('pets/');   // <<--- Aquí falla
    this.pets = res.data;
  } catch(e){
    console.error(e);
    alert('Error cargando mascotas');    // <<--- este es el mensaje que ves
  } finally {
    this.loading = false;
  }
},
    goEdit(pet){ this.$router.push(`/pets/edit/${pet.id}`); },
    confirmDelete(pet){
      if(!confirm(`Eliminar ${pet.name}?`)) return;
      api.delete(`pets/${pet.id}/`).then(()=> this.fetchPets()).catch(e=>{console.error(e); alert('Error eliminando');});
    },
    openAssignAction(pet){
      this.currentPet = pet;
      this.actionType = '';
      this.scheduled_at = null;
      this.notes = '';
      this.showAssignModal = true;
    },
    closeAssign(){ this.showAssignModal = false; this.currentPet = null; },
    async submitAssign(){
      if(!this.actionType) return alert('Escribe la acción');
      try{
        await api.post(`pets/${this.currentPet.id}/add_action/`, {
          action_type: this.actionType,
          notes: this.notes,
          scheduled_at: this.scheduled_at || null
        });
        alert('Acción asignada ✔');
        this.closeAssign();
        this.fetchPets();
      }catch(e){ console.error(e); alert('Error asignando acción'); }
    }
  },
  mounted(){ this.fetchPets(); }
};
</script>

<style scoped>
.container{ max-width:1100px; margin: 24px auto; padding: 8px; }
.page-header{ display:flex; justify-content:space-between; align-items:center; gap:8px; }
.grid { display:grid; grid-template-columns: repeat(auto-fill,minmax(260px,1fr)); gap:14px; margin-top:16px; }
.empty{ text-align:center; padding:30px; color:#666; }
.overlay{ position:fixed; inset:0; background:rgba(0,0,0,.45); display:flex; align-items:center; justify-content:center; z-index:1200; }
.modal{ background:#fff; padding:18px; border-radius:8px; width:100%; max-width:480px; }
.modal-actions{ display:flex; gap:8px; margin-top:10px; justify-content:flex-end; }
.center{ text-align:center; padding:20px; }
.btn{ background:#2b6cb0; color:#fff; padding:8px 12px; border-radius:8px; text-decoration:none; }
.btn.ghost{ background:transparent; border:1px solid #cbd5e0; color:#2d3748; }
</style>
