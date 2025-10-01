<template>
  <div class="foods-root">
    <div class="card">
      <header class="card-head">
        <h2>📦 Gestión de Productos</h2>
      </header>

      <!-- Formulario -->
      <form class="product-form" @submit.prevent="addProduct">
        <input v-model.trim="product.name" placeholder="Nombre *" required />
        <input v-model.trim="product.brand" placeholder="Marca" />
        <input v-model.number="product.price" type="number" step="0.01" placeholder="Precio" />
        <input v-model.number="product.stock" type="number" min="0" placeholder="Stock" />
        <input v-model.trim="product.for_species" placeholder="Especie (opcional)" />
        <button class="btn-primary" :disabled="loading">➕ Guardar</button>
      </form>

      <!-- Mensajes -->
      <transition name="fade">
        <div v-if="error" class="msg error">⚠️ {{ error }}</div>
      </transition>
      <transition name="fade">
        <div v-if="success" class="msg success">✅ {{ success }}</div>
      </transition>

      <!-- Tabla de productos -->
      <div v-if="loading" class="loading">⏳ Cargando productos...</div>
      <table v-else-if="products && products.length" class="products-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Marca</th>
            <th>Precio</th>
            <th>Stock</th>
            <th>Especie</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in products" :key="p.id">
            <td>{{ p.id }}</td>
            <td class="highlight">{{ p.name }}</td>
            <td>{{ p.brand || "—" }}</td>
            <td>{{ formatPrice(p.price) }}</td>
            <td>{{ p.stock }}</td>
            <td>{{ p.for_species || "—" }}</td>
            <td class="actions">
              <button class="btn-danger" @click="deleteProduct(p.id)">🗑️</button>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-else class="muted">No hay productos registrados.</div>
    </div>
  </div>
</template>

<script>
import api from "../api";

export default {
  name: "FoodsSingleCard",
  data() {
    return {
      products: [],
      product: { name: "", brand: "", price: 0, stock: 0, for_species: "" },
      loading: false,
      error: "",
      success: "",
    };
  },
  methods: {
    async fetchProducts() {
      try {
        this.loading = true;
        const res = await api.get("food-products/");
        this.products = Array.isArray(res.data) ? res.data : [];
      } catch (err) {
        console.error("Error cargando productos:", err?.response?.data || err);
        this.error = "No se pudieron cargar los productos.";
      } finally {
        this.loading = false;
      }
    },
    formatPrice(value) {
      const n = Number(value);
      return Number.isNaN(n) ? value : "$" + n.toFixed(2);
    },
    async addProduct() {
      this.error = "";
      this.success = "";
      if (!this.product.name.trim()) {
        this.error = "El nombre es obligatorio.";
        return;
      }
      const payload = {
        ...this.product,
        price: Number(this.product.price).toFixed(2),
      };
      try {
        this.loading = true;
        await api.post("food-products/", payload);
        this.success = "Producto creado correctamente";
        await this.fetchProducts();
        this.product = { name: "", brand: "", price: 0, stock: 0, for_species: "" };
      } catch (err) {
        console.error("Error creando producto:", err?.response?.data || err);
        this.error = "No se pudieron guardar los datos.";
      } finally {
        this.loading = false;
      }
    },
    async deleteProduct(id) {
      if (!confirm("¿Seguro que deseas eliminar este producto?")) return;
      try {
        this.loading = true;
        await api.delete(`food-products/${id}/`);
        this.success = "Producto eliminado correctamente";
        await this.fetchProducts();
      } catch (err) {
        console.error("Error eliminando producto:", err?.response?.data || err);
        this.error = "No se pudo eliminar el producto.";
      } finally {
        this.loading = false;
      }
    },
  },
  mounted() {
    this.fetchProducts();
  },
};
</script>

<style scoped>
.foods-root {
  max-width: 950px;
  margin: 20px auto;
  padding: 16px;
  font-family: "Segoe UI", Roboto, Arial, sans-serif;
  color: #222;
}
.card {
  background: #fff;
  border-radius: 14px;
  padding: 20px;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.1);
}
.card-head {
  background: linear-gradient(135deg, #2b8aef, #1d6fdd);
  color: white;
  padding: 14px;
  border-radius: 10px;
  margin-bottom: 20px;
}
.card-head h2 {
  margin: 0;
  font-size: 22px;
  font-weight: 600;
}
.product-form {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 16px;
}
.product-form input {
  flex: 1;
  min-width: 160px;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #ddd;
  font-size: 14px;
}
.btn-primary {
  background: #2b8aef;
  color: #fff;
  padding: 10px 18px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: background 0.2s ease, transform 0.1s;
}
.btn-primary:hover {
  background: #196ad7;
  transform: scale(1.05);
}
.btn-danger {
  background: #e63946;
  color: #fff;
  padding: 6px 12px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  transition: background 0.2s ease, transform 0.1s;
}
.btn-danger:hover {
  background: #c1121f;
  transform: scale(1.05);
}
.products-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 12px;
  font-size: 15px;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.products-table th,
.products-table td {
  padding: 12px;
  border: 1px solid #eee;
  text-align: center;
}
.products-table th {
  background: #f8fafc;
  font-weight: 600;
}
.products-table tr:nth-child(even) {
  background: #f9fbff;
}
.products-table tr:hover {
  background: #eef6ff;
}
.highlight {
  font-weight: 600;
  color: #2b8aef;
}
.msg {
  margin: 12px 0;
  padding: 10px 14px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}
.msg.error {
  background: #ffecec;
  color: #900;
  border: 1px solid #f5c2c2;
}
.msg.success {
  background: #e8ffe9;
  color: #0a7a0a;
  border: 1px solid #b8e6c1;
}
.loading {
  margin: 10px 0;
  color: #555;
}
.muted {
  color: #666;
  font-style: italic;
  margin-top: 8px;
}
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
.actions {
  display: flex;
  justify-content: center;
  gap: 6px;
}
</style>
