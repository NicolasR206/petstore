<template>
  <div class="pets">
    <h2>Tienda de Mascotas</h2>
    <ul>
      <li v-for="pet in pets" :key="pet.id">
        {{ pet.name }} - {{ pet.category }} - ${{ pet.price }}
      </li>
    </ul>
  </div>
</template>

<script>
import axios from "axios";

export default {
  name: "PetList",
  data() {
    return {
      pets: [],
    };
  },
  mounted() {
    axios.get("http://127.0.0.1:8000/api/pets/")
      .then(res => {
        this.pets = res.data;
      });
  }
};
</script>

<style scoped>
.pets {
  padding: 20px;
  font-family: Arial, sans-serif;
}
h2 {
  color: #2c3e50;
}
</style>
