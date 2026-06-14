import { createRouter, createWebHistory } from 'vue-router'
import PortalCiudadano from '../views/PortalCiudadano.vue'
import PanelMunicipal from '../views/PanelMunicipal.vue'

const routes = [
  {
    path: '/',
    name: 'PortalCiudadano',
    component: PortalCiudadano
  },
  {
    path: '/panel',
    name: 'PanelMunicipal',
    component: PanelMunicipal
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
