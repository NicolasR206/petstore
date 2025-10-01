import { createRouter, createWebHistory } from 'vue-router';
import Home from '../views/Home.vue';
import Pets from '../views/Pets.vue';
import AddEditPet from '../views/AddEditPet.vue';
import Foods from '../views/Foods.vue';
import Accessories from '../views/Accessories.vue';

const routes = [
  { path: '/', component: Home },
  { path: '/pets', component: Pets },
  { path: '/pets/add', component: AddEditPet },
  { path: '/pets/edit/:id', component: AddEditPet, props: true },
  { path: '/foods', component: Foods },
  { path: '/accessories', component: Accessories },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;