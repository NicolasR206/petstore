<template>
  <section class="home">
    <!-- HERO -->
    <header class="hero">
      <div class="hero-inner container">
        <div class="hero-text">
          <h1>PetStore — <span class="accent">cuida</span> y <span class="accent">ama</span> a tus mascotas</h1>
          <p class="lead">
            Encuentra mascotas, alimentos y accesorios. Administra adopciones, servicios y el inventario desde una sola interfaz.
          </p>
          <div class="hero-ctas">
            <router-link to="/pets" class="btn primary">Ver Mascotas</router-link>
            <router-link to="/foods" class="btn ghost">Ver Alimentos</router-link>
          </div>
        </div>

        <div class="hero-visual" aria-hidden="true">
          <!-- imagen optimizada en assets (mejor: usar <img srcset>) -->
          <img src="/src/assets/hero-pets.jpg" alt="Mascotas felices" />
        </div>
      </div>
    </header>

    <!-- STATS -->
    <section class="stats container">
      <StatCard title="Mascotas" :value="counts.pets" icon="🐶" />
      <StatCard title="Alimentos" :value="counts.foods" icon="🍖" />
      <StatCard title="Accesorios" :value="counts.accessories" icon="🎾" />
      <StatCard title="Servicios" :value="counts.actions" icon="✂️" />
    </section>

    <!-- FEATURES -->
    <section class="features container">
      <h2>¿Qué ofrecemos?</h2>
      <div class="feature-grid">
        <FeatureCard title="Adopciones y ventas" text="Listados completos con edición y control de disponibilidad." />
        <FeatureCard title="Servicios" text="Asigna baño, corte y otros cuidados desde el panel." />
        <FeatureCard title="Control de inventario" text="Administra alimentos y accesorios con stock y precios." />
        <FeatureCard title="Historial de alimentación" text="Registra lo que se da a cada mascota dentro de la tienda." />
      </div>
    </section>

    <!-- DESTACADOS -->
    <section class="featured container">
      <div class="featured-header">
        <h2>Mascotas destacadas</h2>
        <router-link to="/pets" class="link">Ver todas</router-link>
      </div>

      <div class="grid">
        <article v-for="pet in featured" :key="pet.id" class="card pet-card">
          <div class="card-media">
            <!-- si no tienes imágenes reales, usa placeholders/avatars -->
            <img :src="pet.image || '/src/assets/pet-placeholder.jpg'" :alt="pet.name" />
          </div>
          <div class="card-body">
            <h3>{{ pet.name }}</h3>
            <p class="muted">{{ pet.species }} • {{ pet.age }} años</p>
            <p class="price">₱ {{ pet.price }}</p>
            <div class="card-actions">
              <router-link :to="`/pets/edit/${pet.id}`" class="btn small">Editar</router-link>
              <router-link to="/pets" class="btn small ghost">Detalles</router-link>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- CTA final -->
    <section class="cta container">
      <div class="cta-inner">
        <h3>¿Listo para gestionar tu tienda?</h3>
        <div>
          <router-link to="/pets/add" class="btn primary">Agregar Mascota</router-link>
          <router-link to="/accessories" class="btn ghost">Gestionar Accesorios</router-link>
        </div>
      </div>
    </section>
  </section>
</template>

<script>
import api from '../api';
import StatCard from '../components/StatCard.vue';
import FeatureCard from '../components/FeatureCard.vue';

export default {
  components: { StatCard, FeatureCard },
  data() {
    return {
      counts: { pets: 0, foods: 0, accessories: 0, actions: 0 },
      featured: []
    };
  },
  methods: {
    async fetchCounts() {
      try {
        // Traemos las listas y usamos su longitud
        const [petsRes, foodsRes, accRes, actionsRes] = await Promise.all([
          api.get('pets/'),
          api.get('food-products/'),
          api.get('accessories/'),
          api.get('service-actions/')
        ]);
        this.counts.pets = petsRes.data.length;
        this.counts.foods = foodsRes.data.length;
        this.counts.accessories = accRes.data.length;
        this.counts.actions = actionsRes.data.length;
      } catch (e) {
        console.error('Error fetching counts', e);
      }
    },
    async fetchFeatured() {
      try {
        const res = await api.get('pets/?ordering=-created_at&limit=6'); // si tu API acepta params
        this.featured = res.data.slice(0, 6);
      } catch (e) {
        // fallback simple: obtener todo y mostrar primeros 6
        try {
          const r = await api.get('pets/');
          this.featured = r.data.slice(0,6);
        } catch (err) { console.error(err); }
      }
    }
  },
  async mounted() {
    await Promise.all([this.fetchCounts(), this.fetchFeatured()]);
  }
};
</script>

<style scoped>
/* ajustes locales que complementan styles.css */
.hero { padding: 80px 0 40px; background: linear-gradient(180deg,#f0f9ff,#fff); }
.hero-inner{ display:flex; gap:28px; align-items:center; justify-content:space-between; }
.hero-text{ flex:1; max-width:60%; }
.hero-text h1{ font-size:2.1rem; margin:0 0 8px; line-height:1.05; }
.lead{ color:#475569; margin-bottom:16px; font-size:1.05rem; }
.hero-ctas { display:flex; gap:12px; }
.hero-visual img{ width:380px; max-width:40vw; border-radius:12px; box-shadow:0 12px 30px rgba(20,20,60,.08); object-fit:cover; }

.stats{ display:flex; gap:12px; margin-top:18px; justify-content:space-between; flex-wrap:wrap; }
.features{ margin-top:36px; }
.feature-grid{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin-top:12px; }
.feature-grid h2{ margin-bottom:8px; }

.featured{ margin-top:28px; }
.featured-header{ display:flex; justify-content:space-between; align-items:center; }
.grid{ display:grid; grid-template-columns: repeat(auto-fit,minmax(220px,1fr)); gap:12px; margin-top:12px; }
.pet-card .card-media img{ width:100%; height:160px; object-fit:cover; border-radius:8px; }
.price{ color:#2f855a; font-weight:700; margin-top:6px; }

.cta{ margin-top:30px; padding:18px; background:linear-gradient(90deg,#ffffff, #f8fff9); border-radius:10px; display:flex; justify-content:center; }
.cta-inner{ display:flex; gap:18px; align-items:center; justify-content:space-between; width:100%; max-width:1000px; }
@media (max-width:900px){
  .hero-inner{ flex-direction:column-reverse; text-align:center; }
  .hero-text{ max-width:100%; }
  .hero-visual img{ max-width:70%; }
  .cta-inner{ flex-direction:column; gap:12px; }
}
</style>
