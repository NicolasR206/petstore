<!-- src/components/PetCard.vue -->
<template>
  <article class="pet-card">
    <div class="pet-card-body">
      <h3>{{ pet.name }} <small>({{ pet.species }})</small></h3>
      <p class="meta">Edad: {{ pet.age }} • ${{ pet.price }}</p>
      <p class="desc">{{ pet.description || 'Sin descripción' }}</p>
    </div>
    <div class="pet-card-actions">
      <button @click="$emit('edit', pet)">Editar</button>
      <button @click="$emit('delete', pet)" class="danger">Eliminar</button>
      <button @click="$emit('assign', pet)" class="ghost">Asignar acción</button>
    </div>
  </article>
</template>

<script>
export default { props: { pet: { type: Object, required: true } } };
</script>

<style scoped>
.pet-card{
  background:#fff; border-radius:8px; padding:12px; box-shadow:0 2px 6px rgba(0,0,0,.06);
  display:flex; flex-direction:column; justify-content:space-between;
}
.pet-card h3{ margin:0 0 6px; }
.pet-card .meta{ margin:0 0 8px; color:#555; font-size:.9rem; }
.pet-card .desc{ color:#333; font-size:.95rem; min-height:34px; }
.pet-card-actions{ display:flex; gap:8px; margin-top:10px; }
button{ padding:6px 10px; border-radius:6px; border:1px solid transparent; cursor:pointer; background:#2b6cb0; color:#fff; }
button.danger{ background:#e53e3e; }
button.ghost{ background:transparent; border:1px solid #cbd5e0; color:#2d3748; }
</style>
