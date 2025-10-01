<!-- src/components/Navbar.vue -->
<template>
  <header class="navbar">
    <div class="nav-inner">
      <div class="brand">
        <router-link to="/" class="brand-link">🐾 PetStore</router-link>
      </div>

      <nav class="nav-links" :class="{ open: menuOpen }">
        <router-link to="/" exact-active-class="active">Página inicial</router-link>
        <router-link to="/pets" active-class="active">Mascotas</router-link>
        <router-link to="/foods" active-class="active">Alimentos</router-link>
        <router-link to="/accessories" active-class="active">Accesorios</router-link>
      </nav>

      <button class="hamburger" @click="menuOpen = !menuOpen" aria-label="menu">
        <span class="bar" />
        <span class="bar" />
        <span class="bar" />
      </button>
    </div>
  </header>
</template>

<script>
export default {
  data() { return { menuOpen: false }; },
  watch: {
    // cerrar menu al cambiar ruta
    $route() { this.menuOpen = false; }
  }
};
</script>

<style scoped>
.navbar {
  position: fixed;
  top: 0; left: 0; right: 0;
  background: linear-gradient(90deg,#2b6cb0,#2f855a);
  color: #fff;
  z-index: 1000;
  box-shadow: 0 2px 8px rgba(0,0,0,0.12);
}
.nav-inner {
  max-width: 1100px;
  margin: 0 auto;
  display:flex;
  align-items:center;
  justify-content:space-between;
  padding: 12px 18px;
}
.brand-link { color: #fff; font-weight: 800; font-size: 1.2rem; text-decoration: none; }
.nav-links {
  display:flex; gap:18px; align-items:center;
}
.nav-links a { color: #e6f7ff; text-decoration:none; font-weight:600; padding:6px 8px; border-radius:6px; }
.nav-links a.active { background: rgba(255,255,255,0.12); color: #fff; }
.hamburger { display:none; background:none; border:none; cursor:pointer; }
.hamburger .bar { display:block; width:22px; height:2px; background:#fff; margin:4px 0; border-radius:2px; }

/* mobile */
@media (max-width:720px){
  .nav-links { 
    position:fixed; top:56px; right:0; width:200px; height:calc(100vh - 56px);
    flex-direction:column; background:linear-gradient(180deg,#2b6cb0,#22543d);
    padding:12px; transform: translateX(100%); transition: transform .18s ease;
  }
  .nav-links.open { transform: translateX(0); }
  .hamburger { display:block; color:#fff; }
}
</style>
